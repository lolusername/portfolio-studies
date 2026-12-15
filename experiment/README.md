# Repeating the experiment

[Back to the sixteen images](../README.md)

The gallery is a record of one run. This folder contains its training settings, the sampler that made the four PNGs, and a standalone way to prepare the files and run the same steps. The gallery stays separate from anything you generate.

## Read the evidence without installing a model

Open [the settings for seed 2](../images/seeds/02.json). The two quotation marks in `"prompt": ""` mean the text input was empty. The long value beside `lora_sha256` identifies the trained adapter. Compare it with [seed 4](../images/seeds/04.json). The adapter and all the settings match except for the seed. The duration records the time each render took.

Run `python3 verify.py` from the repository root to check all 16 file hashes, the gallery links and the recorded settings using only Python's standard library.

## Try your own twelve

Use a fresh copy of this repository for each selection. Put twelve distinct stills in a folder outside it. JPEG, PNG and WebP work. A single frame from a film counts as one image. Use work you have permission to train on.

Try picking one thing you want to follow across subjects, such as the way you draw an edge. A dozen nearly identical frames from the same shot would give that shot nearly all the influence. Here, two selections from *Flower Field* already accounted for one sixth of the training examples.

### 1. Set up a Mac

The original run used an Apple M3 Max with 128 GB of unified memory, Python 3.12 and [MFLUX](https://github.com/mflux-community/mflux/blob/main/src/mflux/models/flux2/README.md#training) 0.24.0. The same full-precision settings can exceed the memory of smaller machines. Connect power. Allow space for about 16 GB of model files, the Python environment, temporary downloads and training checkpoints.

With [uv](https://docs.astral.sh/uv/) installed, open Terminal at the repository root.

```sh
cd experiment
uv venv --python 3.12
source .venv/bin/activate
uv pip install -r requirements.txt
```

### 2. Check the selection

```sh
python run.py --images "/path/to/your/twelve"
```

Replace the quoted path with your folder. Leave off the `--images` option to check the set from the gallery. The check prepares numbered copies with blank text files, then validates the training configuration. It does not download the model or begin training.

### 3. Download once and train locally

```sh
python fetch.py
python run.py --images "/path/to/your/twelve" --train
```

The first command downloads the [pinned model revision](https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B/tree/a3b4f4849157f664bdbc776fd7453c2783562f4d). It takes no artwork as input. The second command runs offline, learns an adapter and makes four pictures. Use the same folder option as in step 2. To repeat the portfolio run, omit that option in both steps.

The portfolio training loop took about 23 minutes. Rendering the four images took about another six and a half minutes. Timing and pixels can vary with the hardware and software.

The new adapter is `image-only.safetensors`. Open `renders/image-only/` to find the four images and their settings. They stay on the machine. The repository excludes these files, the training copies, the checkpoints and model weights from Git.

### 4. Change one thing at a time

For new starting noise with the same adapter, run the following command from the same directory.

```sh
python draw.py --seeds 5 6 7 8 --output renders/second-set
```

To see how a different selection affects the result, train again in a fresh copy of the repository and keep seeds 1–4. Compare the pairs at the same seed. A recurring shape can suggest a useful direction for a sketch or a material test. A few outputs alone cannot establish which training image caused it.

## Studio record

| Setting | Original run |
| --- | --- |
| Base | Black Forest Labs FLUX.2 Klein Base 4B, unquantized |
| Dataset | 12 distinct images from 11 projects, including 4 motion stills |
| Training size | Original proportions approximated on a 16-pixel grid, with a target area of 512 × 512 pixels |
| Adapter | Rank 8 at 100 projections, 12,042,240 trainable parameters |
| Optimization | AdamW, learning rate 0.0001, eight warmup steps |
| Training | Seed 1947, one image per update, 20 shuffled passes, 240 updates |
| Sampling | 768 × 768, 32 Euler steps, LoRA strength 1, guidance 1 |
| Text | Empty for every training example and sample, with standard tokenizer formatting |
| Outputs | First four consecutive seeds, no input image, rerolls or retouching |

[Training configuration](train.json) · [Blank text check](image_only.py) · [Sampler](draw.py) · [File index](../images/index.json)
