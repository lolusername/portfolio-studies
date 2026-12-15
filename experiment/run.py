"""Check the twelve images. With --train, fit a fresh LoRA and sample seeds 1–4."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from zipfile import ZipFile

from PIL import Image

from image_only import ADAPTER, CONFIG, DATA

HERE = Path(__file__).resolve().parent
PORTFOLIO = HERE.parent / 'images' / 'portfolio'
EXTENSIONS = {'.png', '.jpg', '.jpeg', '.webp'}


def prepare(folder):
    sources = sorted(p for p in folder.iterdir()
                     if p.is_file() and p.suffix.lower() in EXTENSIONS and not p.name.startswith('.'))
    if len(sources) != 12:
        raise ValueError(f'Found {len(sources)} images. This recipe uses exactly 12.')
    hashes = [sha256(p.read_bytes()).hexdigest() for p in sources]
    if len(set(hashes)) != 12:
        raise ValueError('The set contains duplicate files.')
    if folder.resolve() == PORTFOLIO:
        index = json.loads((PORTFOLIO.parent / 'index.json').read_text())
        if hashes != [index[f'images/portfolio/{p.name}']['sha256'] for p in sources]:
            raise ValueError('The original set changed. Use --images for a separate collection.')

    # Training never reads the gallery text, original filenames or any adjacent captions.
    DATA.mkdir(parents=True, exist_ok=True)
    expected = set()
    for number, (src, digest) in enumerate(zip(sources, hashes, strict=True), 1):
        with Image.open(src) as im:
            if im.format not in {'PNG', 'JPEG', 'WEBP'} or im.n_frames != 1:
                raise ValueError(f'Choose a single still for {src.name}.')
            im.verify()
        target = DATA / f'{number:02d}{src.suffix.lower()}'
        if not target.exists():
            shutil.copyfile(src, target)
        if sha256(target.read_bytes()).hexdigest() != digest:
            raise ValueError('Another set was prepared here. Start in a fresh copy of the project.')
        caption = target.with_suffix('.txt')
        if not caption.exists():
            caption.touch()
        if caption.read_bytes():
            raise ValueError(f'Expected an empty file at {caption}.')
        expected.update((target, caption))
    if {p for p in DATA.iterdir() if not p.name.startswith('.')} != expected:
        raise ValueError('Unexpected files in the training folder. Use a fresh copy.')

    cfg = json.loads(Path('train.json').read_text())
    cfg['data'] = str(DATA.resolve())
    cfg['model_path'] = str(Path(cfg['model_path']).resolve())
    CONFIG.parent.mkdir(exist_ok=True)
    CONFIG.write_text(json.dumps(cfg, indent=2))
    return cfg


def export(checkpoint, total):
    import numpy as np
    from safetensors.numpy import load

    with ZipFile(checkpoint) as z:
        files = json.loads(z.read('checkpoint.json'))['files']
        actual = json.loads(z.read(files['iterator']))['num_iterations']
        data = z.read(files['lora_adapter'])
    weights = load(data)
    if actual != total or len(weights) != 200:
        raise ValueError('Expected a complete 100-layer adapter.')
    if not all(np.isfinite(w).all() and np.any(w) for w in weights.values()):
        raise ValueError('Found an empty or invalid weight tensor.')
    with ADAPTER.open('xb') as f:
        f.write(data)
    print('Saved', ADAPTER, sha256(data).hexdigest(), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--images', type=Path, default=PORTFOLIO)
    parser.add_argument('--train', action='store_true')
    options = parser.parse_args()
    folder = options.images.expanduser().resolve()
    os.chdir(HERE)
    os.environ.update(HF_HUB_OFFLINE='1', TRANSFORMERS_OFFLINE='1',
                      HF_HUB_DISABLE_TELEMETRY='1', MPLBACKEND='Agg',
                      TOKENIZERS_PARALLELISM='false', PYTHONUNBUFFERED='1')
    cfg = prepare(folder)
    train = [sys.executable, 'image_only.py', '--config', str(CONFIG)]
    subprocess.run([*train, '--dry-run'], check=True)
    print('Verified 12 images and 12 empty captions.', flush=True)
    if not options.train:
        return

    root = Path(cfg['checkpoint']['output_path'])
    if root.exists() or ADAPTER.exists() or Path('renders/image-only').exists():
        parser.error('This directory already has a run. Use a fresh copy to train again.')
    if not (Path(cfg['model_path']) / 'model_index.json').is_file():
        parser.error('Download the model first with python fetch.py.')
    subprocess.run(train, check=True)
    total = 12 * cfg['training_loop']['num_epochs']
    export(root / 'checkpoints' / f'{total:07d}_checkpoint.zip', total)
    subprocess.run([sys.executable, 'draw.py'], check=True)


if __name__ == '__main__':
    main()
