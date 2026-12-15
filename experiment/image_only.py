"""Prepare an isolated, caption-free fine-tune and run MFLUX with blank text."""
from pathlib import Path

CONFIG = Path('runs/image-only.json')
DATA = Path('dataset/image-only')
ADAPTER = Path('image-only.safetensors')
OUTPUT = Path('renders/image-only')


def allow_blank_only():
    # With MFLUX 0.24 the default empty-string shortcut gives Qwen zero tokens.
    # Keep its normal wrapper and padding for empty content, identically at train and sample time.
    from mflux.models.common.tokenizer import LanguageTokenizer
    tokenize = LanguageTokenizer.tokenize

    def blank(self, prompt, *args, **kwargs):
        values = [prompt] if isinstance(prompt, str) else prompt
        if not values or any(p != '' for p in values):
            raise ValueError('Image-only mode requires empty text.')
        kwargs['keep_empty'] = True
        return tokenize(self, prompt, *args, **kwargs)

    LanguageTokenizer.tokenize = blank


if __name__ == '__main__':
    from mflux.models.common.cli.train import main
    allow_blank_only()
    main()
