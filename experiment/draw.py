"""Sample the image-only LoRA from noise, varying only the random seed."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import time

from image_only import ADAPTER, OUTPUT, allow_blank_only

for name in ('HF_HUB_OFFLINE', 'HF_HUB_DISABLE_TELEMETRY', 'TRANSFORMERS_OFFLINE'):
    os.environ[name] = '1'
os.environ['TOKENIZERS_PARALLELISM'] = 'false'


def settings(seed):
    return dict(seed=seed, prompt='', width=768, height=768, guidance=1.0,
                num_inference_steps=32, scheduler='flow_match_euler_discrete')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=OUTPUT)
    parser.add_argument('--seeds', nargs='+', type=int, default=[1, 2, 3, 4])
    opts = parser.parse_args()
    opts.output.mkdir(parents=True, exist_ok=True)
    paths = [opts.output / f'{seed:02d}.png' for seed in opts.seeds]
    if len(set(paths)) != len(paths) or any(p.exists() for p in paths):
        parser.error('Use different seeds or a new output folder to preserve existing files.')

    import mlx.core as mx
    from mflux.models.common.config.model_config import ModelConfig
    from mflux.models.flux2.variants import Flux2Klein

    allow_blank_only()
    cfg = ModelConfig.flux2_klein_base_4b()
    mx.set_cache_limit(10000000000)
    digest = hashlib.sha256(ADAPTER.read_bytes()).hexdigest()
    print('Loading', cfg.model_name, ADAPTER, digest, flush=True)
    model = Flux2Klein(model_config=cfg, model_path='weights/klein-base-4b',
                       lora_paths=[str(ADAPTER.resolve())], lora_scales=[1.0])
    if not model.lora_paths:
        raise RuntimeError('No adapter loaded')
    for seed, path in zip(opts.seeds, paths, strict=True):
        args = settings(seed)
        print('Rendering', path, flush=True)
        start = time.monotonic()
        result = model.generate_image(**args)
        assert result.image.size == (args['width'], args['height'])
        record = {**args, 'model': cfg.model_name, 'lora_sha256': digest,
                  'lora_strength': 1.0, 'duration': round(time.monotonic()-start, 1)}
        tmp = path.with_suffix('.tmp')
        result.image.save(tmp, format='PNG')
        path.with_suffix('.json').write_text(json.dumps(record, indent=2))
        tmp.replace(path)
        print('Saved', path, record['duration'], 'seconds', flush=True)
        mx.clear_cache()


if __name__ == '__main__':
    main()
