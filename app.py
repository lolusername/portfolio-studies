"""Local gallery. The app process never imports MLX or loads model weights."""
from contextlib import asynccontextmanager
import json
import os
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from starlette.middleware.trustedhost import TrustedHostMiddleware

from jobs import Jobs

ROOT = Path(__file__).resolve().parent
STATIC = ROOT / "static"
INDEX = json.loads((ROOT / "images/index.json").read_text())
LOCAL = ROOT / ".local"


def engine_path() -> Path:
    if folder := os.getenv("PORTFOLIO_ENGINE"):
        return Path(folder).expanduser().resolve()
    linked = LOCAL / "engine"
    return linked.resolve() if linked.is_dir() else ROOT / "experiment"


def samples(output: Path) -> dict[int, Path]:
    """Only serve finished, numbered pairs from the sampler's output directory."""
    files = {}
    for image in output.glob("*/*.png"):
        if image.is_symlink() or image.parent.is_symlink() or not image.stem.isdecimal():
            continue
        record = image.with_suffix(".json")
        if record.is_symlink() or not record.is_file():
            continue
        try:
            data = json.loads(record.read_text())
            seed = int(image.stem)
            if seed > 4 and isinstance(data, dict) and data.get("seed") == seed:
                files[seed] = image
        except (OSError, ValueError):
            continue
    return files


def create_app(engine: Path, output: Path) -> FastAPI:
    jobs = Jobs(engine, output)

    @asynccontextmanager
    async def lifespan(app):
        yield
        jobs.close()

    app = FastAPI(title="Portfolio Studies", lifespan=lifespan)
    app.add_middleware(TrustedHostMiddleware, allowed_hosts=["localhost", "127.0.0.1"])
    app.mount("/static", StaticFiles(directory=STATIC), name="static")
    app.mount("/images", StaticFiles(directory=ROOT / "images"), name="images")

    @app.get("/", include_in_schema=False)
    def home():
        return FileResponse(STATIC / "index.html", headers={"Cache-Control": "no-cache"})

    @app.get("/api/gallery")
    def gallery():
        status = jobs.status()
        originals, studies = [], []
        for path, entry in INDEX.items():
            item = {"url": "/" + path, "alt": entry["alt"]}
            if "seed" in entry:
                studies.append({**item, "seed": entry["seed"]})
            else:
                originals.append({**item, "title": entry["work"], "size": entry["size"]})
        for seed in sorted(samples(output)):
            studies.append({"seed": seed, "alt": f"Study {seed:02}", "url": f"/api/studies/{seed}.png"})
        return {"studies": studies, "originals": originals, "job": status}

    @app.get("/api/studies/{seed}.png", response_class=FileResponse)
    def study(seed: int):
        file = samples(output).get(seed)
        if not file:
            raise HTTPException(404, "Study not found")
        return FileResponse(file, media_type="image/png")

    @app.post("/api/generate", status_code=202)
    def generate(request: Request):
        # Only local UI requests can start GPU work. The client supplies no command or path.
        origin = request.headers.get("origin")
        if (request.headers.get("x-portfolio-action") != "generate"
                or (origin and origin != str(request.base_url).rstrip("/"))):
            raise HTTPException(403, "Start a batch from this gallery.")
        first = max(samples(output), default=4) + 1
        try:
            return jobs.start(first)
        except RuntimeError as error:
            raise HTTPException(409, str(error)) from error

    return app


app = create_app(engine_path(), LOCAL / "renders")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
