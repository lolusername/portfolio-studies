"""Download the exact FLUX revision once. No artwork is needed for this step."""
from huggingface_hub import snapshot_download

REPO = "black-forest-labs/FLUX.2-klein-base-4B"
REVISION = "a3b4f4849157f664bdbc776fd7453c2783562f4d"


if __name__ == "__main__":
    snapshot_download(
        repo_id=REPO,
        revision=REVISION,
        local_dir="weights/klein-base-4b",
        allow_patterns=[
            "transformer/*", "text_encoder/*", "vae/*", "tokenizer/*",
            "scheduler/*", "model_index.json", "LICENSE.md", "README.md",
        ],
    )
