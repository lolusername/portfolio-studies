"""Check the published gallery and run records without model dependencies."""
from collections import Counter
from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent


class Gallery(HTMLParser):
    def __init__(self):
        super().__init__()
        self.images = []

    def handle_starttag(self, tag, attrs):
        props = dict(attrs)
        if tag == 'img':
            if not props.get('alt', '').strip():
                raise ValueError('An image is missing its description')
            self.images.append(props['src'])


def verify():
    index = json.loads((ROOT / 'images/index.json').read_text())
    gallery = Gallery()
    gallery.feed((ROOT / 'README.md').read_text())
    expected = [f'images/portfolio/{n:02d}.webp' for n in range(1, 13)]
    expected += [f'images/seeds/{n:02d}.png' for n in range(1, 5)]
    if Counter(gallery.images) != Counter(expected) or set(index) != set(expected):
        raise ValueError('Expected each of the 16 indexed images exactly once')
    digests = set()
    for name in expected:
        digest = sha256((ROOT / name).read_bytes()).hexdigest()
        if digest != index[name]['sha256'] or digest in digests:
            raise ValueError(f'Changed or repeated image at {name}')
        digests.add(digest)

    shared = None
    for seed in range(1, 5):
        record = json.loads((ROOT / f'images/seeds/{seed:02d}.json').read_text())
        if record.pop('seed') != seed or record.pop('duration') <= 0:
            raise ValueError(f'Invalid seed or duration for image {seed}')
        if (record['prompt'] != '' or record['guidance'] != 1 or record['lora_strength'] != 1
                or not re.fullmatch('[a-f0-9]{64}', record['lora_sha256'])):
            raise ValueError('Check the prompt, guidance and adapter')
        if shared is not None and shared != record:
            raise ValueError('The four samples have different settings')
        shared = record
    print('Verified 12 originals, 4 samples, empty prompts and one shared adapter checksum.')


if __name__ == '__main__':
    verify()
