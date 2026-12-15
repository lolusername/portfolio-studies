# Mac setup

[Portfolio Studies](../README.md)

The app uses a separate Python environment for the image model. The original run used an M3 Max with 128 GB of unified memory. Allow about 16 GB for the model, plus room for downloads, checkpoints and the Python environment. The unquantized model may exceed the memory of smaller Macs.

## Train the adapter

Connect your Mac to power. From the repository root, prepare the Python environment with [uv](https://docs.astral.sh/uv/).

```sh
cd experiment
uv venv --python 3.12
source .venv/bin/activate
uv pip install -r requirements.txt
python run.py
```

The last command checks the included twelve portfolio images and prepares numbered copies with empty captions. To use your own set, add `--images "/path/to/your/folder"` to **both** invocations of `run.py` from the start. Use twelve distinct stills in JPEG, PNG or WebP format. Each set needs its own fresh checkout.

```sh
python fetch.py
python run.py --train
```

The download uses a [pinned FLUX revision](https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B/tree/a3b4f4849157f664bdbc776fd7453c2783562f4d). The training command runs offline and saves `image-only.safetensors` and four preview images in `renders/image-only/`. The original training loop took 23 minutes. Pixel values and timing can vary across machines.

## Generate from the gallery

From the repository root in a separate Terminal window, run `uv run app.py` and open [the gallery](http://127.0.0.1:8000/). Choose **Generate four**. The app starts with seed 5 after the four published examples. Each batch uses the next four seeds. Keep the server running and the Mac on power until the batch finishes.

The app looks for the model in `experiment/`. To use an existing installation of this workflow, set `PORTFOLIO_ENGINE` to its directory before starting the app. That directory needs `.venv/bin/python` with [MFLUX](https://github.com/mflux-community/mflux/blob/main/src/mflux/models/flux2/README.md#training) 0.24.0, `image-only.safetensors` and `weights/klein-base-4b/`.

## Settings

| | |
| --- | --- |
| Base model | FLUX.2 Klein Base 4B |
| Training | 12 images, 20 passes, one image per update |
| Adapter | Rank 8 across 100 projections |
| Output | 768 × 768 px, 32 steps, LoRA strength 1, guidance 1 |
| Text | Blank during training and generation |

Run `python3 verify.py` from the repository root to check the published images and settings. Run `uv run python -m unittest discover -s tests` to test the app with a stand-in sampler.

[Training settings](train.json) · [Sampler](draw.py) · [Recorded settings](../images/seeds/)
