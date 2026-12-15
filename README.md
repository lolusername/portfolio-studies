# Portfolio Studies

[Atilio Barreda II](https://work.atiliobarreda.com/)

I wanted to see what I repeat in my work without noticing. I fine-tuned an image model on my Mac using twelve of my illustrations and animation stills. I left the captions and prompts blank and changed only the random seed.

<p align="center">
  <a href="images/seeds/01.png"><img src="images/seeds/01.png" width="48.41%" alt="Seed 1. Pale citron highlights pool over translucent blue and lavender forms."></a>
  <a href="images/seeds/02.png"><img src="images/seeds/02.png" width="48.41%" alt="Seed 2. A cluster of copper-pink petals rests on a folded, reflective blue surface."></a><br>
  <a href="images/seeds/03.png"><img src="images/seeds/03.png" width="48.41%" alt="Seed 3. Flat, interlocking green and ochre shapes break into orange and violet along the edges."></a>
  <a href="images/seeds/04.png"><img src="images/seeds/04.png" width="48.41%" alt="Seed 4. A glossy green ridge divides a grid of saturated colors, with a small curled form at its center."></a>
</p>

[Image settings](images/seeds/) · [Run the app](#local-app) · [Mac setup](experiment/README.md)

## Work from the portfolio

These are the twelve images I used, including four stills from animations and two studies from *Flower Field*.

<p align="center">
  <a href="images/portfolio/10.webp"><img src="images/portfolio/10.webp" width="33.29%" alt="Lime Study. A bright green lime balances on a metallic cylinder in a pink and sage haze."></a>
  <a href="images/portfolio/05.webp"><img src="images/portfolio/05.webp" width="37.45%" alt="Fake Landscape. An orange disc hangs above reflective green hills split by a blue waterfall."></a>
  <a href="images/portfolio/07.webp"><img src="images/portfolio/07.webp" width="24.96%" alt="Flower Field. A folded pink flower rests on a green square above a peach pedestal."></a>
</p>

*Lime Study · Fake Landscape (motion still) · Flower Field*

<p align="center">
  <a href="images/portfolio/06.webp"><img src="images/portfolio/06.webp" width="35.24%" alt="Flower Field. A turquoise ribbon cuts through three copper and magenta blooms."></a>
  <a href="images/portfolio/09.webp"><img src="images/portfolio/09.webp" width="26.43%" alt="Green Bloom. Pale green flower clusters hover over dark green ripples."></a>
  <a href="images/portfolio/11.webp"><img src="images/portfolio/11.webp" width="34.17%" alt="Metal 7. A sharply creased silver form floats between blue and green ridges."></a>
</p>

*Flower Field · Green Bloom (motion still) · Metal 7*

<p align="center">
  <a href="images/portfolio/01.webp"><img src="images/portfolio/01.webp" width="28.64%" alt="Colorful Wall. Pink, blue and acid green rectangles meet along glossy seams."></a>
  <a href="images/portfolio/02.webp"><img src="images/portfolio/02.webp" width="28.64%" alt="Cube Animation. A pale angular shard floats against a deeper blue field."></a>
  <a href="images/portfolio/03.webp"><img src="images/portfolio/03.webp" width="38.18%" alt="Dreamlike Herbivore. A pink creature with long green fangs hovers above pointed leaves."></a>
</p>

*Colorful Wall · Cube Animation (motion still) · Dreamlike Herbivore*

<p align="center">
  <a href="images/portfolio/04.webp"><img src="images/portfolio/04.webp" width="26.82%" alt="Dumb Algorithm. Four copper rectangles interrupt a field of soft green flowers."></a>
  <a href="images/portfolio/08.webp"><img src="images/portfolio/08.webp" width="36.91%" alt="Flower + Painting. A tiny ochre figure stands on a transparent cylinder amid enormous flowers."></a>
  <a href="images/portfolio/12.webp"><img src="images/portfolio/12.webp" width="31.92%" alt="Texture Study. A pleated silver and bronze form catches light against charcoal gray."></a>
</p>

*Dumb Algorithm · Flower + Painting · Texture Study (motion still)*

## Process

I used [FLUX.2 Klein Base 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B), an image model from Black Forest Labs. It could already make pictures when I downloaded it. That’s what made it possible to work with a small set of my own.

I trained a **LoRA**, a set of adjustments I can switch on and off. The software added noise to an encoded copy of each image and practiced predicting how to get back to the picture. Each attempt updated the LoRA. Twenty passes through the twelve images took about 23 minutes.

I made each study from a different pattern of random noise. The seed is the number that sets that pattern. The model saw numbered files with empty captions. The titles and descriptions here are for readers.

My Mac handled both training and rendering locally. My portfolio was the entire source for this fine-tune. The base model has its own earlier training history, which Black Forest Labs [describes in part](https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B#responsible-ai-development).

## Local app

With [uv](https://docs.astral.sh/uv/) installed, run these commands in Terminal.

```sh
git clone https://github.com/lolusername/portfolio-studies.git
cd portfolio-studies
uv run app.py
```

Open [127.0.0.1:8000](http://127.0.0.1:8000/). Select a study to see it full size, then use the arrow keys or swipe. The **Source images** tab shows the original work.

The FastAPI gallery runs without model weights. **Generate four** becomes available once you [set up a local adapter](experiment/README.md) on an Apple silicon Mac. New batches appear in the gallery as they render. The PNGs and their settings stay in `.local/renders/`, outside Git.

[Image index](images/index.json) · [Portfolio](https://work.atiliobarreda.com/)
