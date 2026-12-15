"""Prepare the portfolio dataset and configure MFLUX."""
from pathlib import Path

CONFIG = Path('runs/image-only.json')
DATA = Path('dataset/image-only')
ADAPTER = Path('image-only.safetensors')
OUTPUT = Path('renders/image-only')


def allow_blank_only():
    # Use the same Qwen wrapper and padding in training and sampling.
    from mflux.models.common.tokenizer import LanguageTokenizer
    tokenize = LanguageTokenizer.tokenize

    def blank(self, prompt, *args, **kwargs):
        values = [prompt] if isinstance(prompt, str) else prompt
        if not values or any(p != '' for p in values):
            raise ValueError('Unexpected text input for this adapter.')
        kwargs['keep_empty'] = True
        return tokenize(self, prompt, *args, **kwargs)

    LanguageTokenizer.tokenize = blank


if __name__ == '__main__':
    from mflux.models.common.cli.train import main
    allow_blank_only()
    main()
