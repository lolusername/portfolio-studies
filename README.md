# Portfolio Studies

[Atilio Barreda II](https://work.atiliobarreda.com/)

In one of my *Flower Field* studies, I put a pink flower on a square of shiny green material. There’s a similar arrangement in the upper right below. The surface is blue and curls up around the flower. Along the bottom edge it gets hard to tell the folds from the petals.

These are the first four pictures I got after fine-tuning an image model on a selection of my work. I left the prompt blank. If I’d typed “flower,” seeing one come back wouldn’t have told me much.

<p align="center">
  <a href="images/seeds/01.png"><img src="images/seeds/01.png" width="48.41%" alt="Seed 1. Pale citron highlights pool over translucent blue and lavender forms."></a>
  <a href="images/seeds/02.png"><img src="images/seeds/02.png" width="48.41%" alt="Seed 2. A cluster of copper-pink petals rests on a folded, reflective blue surface."></a><br>
  <a href="images/seeds/03.png"><img src="images/seeds/03.png" width="48.41%" alt="Seed 3. Flat, interlocking green and ochre shapes break into orange and violet along the edges."></a>
  <a href="images/seeds/04.png"><img src="images/seeds/04.png" width="48.41%" alt="Seed 4. A glossy green ridge divides a grid of saturated colors, with a small curled form at its center."></a>
</p>

*768 × 768 px each. In reading order, the seeds are [1](images/seeds/01.json), [2](images/seeds/02.json), [3](images/seeds/03.json) and [4](images/seeds/04.json).*

A seed determines the pattern of random noise the model starts with. I changed just that number each time and kept all four images as they came out.

## Work from the portfolio

I used the twelve images below. Four are stills from animations. Two are from *Flower Field*, including the pink one at the end of the first row.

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

Laying these out together, I noticed how often I give things a pedestal. The cylinder in *Lime Study* is barely wider than the fruit. In *Flower + Painting* the figure has enough room to walk around on it.

The fourth result reminds me of two pieces at once. The seams between the colors look like *Colorful Wall*. The green strip running across them looks more like a piece of the landscape.

## Process

I ran this experiment on my Mac using [FLUX.2 Klein Base 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B), a generative image model from Black Forest Labs. It could already make pictures when I downloaded it. That’s the part that makes working with a small portfolio possible.

I trained a **LoRA**, a small file of adjustments that I can switch on and off while keeping the original model intact. The software mixed noise into an encoded copy of each image and practiced predicting how to get back to the picture. Each attempt updated the LoRA. With twelve pictures and twenty passes through the set, that came to 240 updates in about 23 minutes.

For training, I used numbered files and left the captions empty. The titles and descriptions on this page are for people looking at the work. When I ran the model with the LoRA, I started each picture from noise and left the text field empty again.

The fine-tuning and rendering ran locally, so there was no need to upload the work to a cloud image service. All the pictures I used for the fine-tune came from my portfolio. The base model had its own earlier training, which Black Forest Labs [describes in part](https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B#responsible-ai-development). I don’t have a full list of those sources.

## Trying a different edit

The two *Flower Field* pictures accounted for a sixth of the training set. To see how much that choice mattered, you could swap them for two studies of metal, train a fresh LoRA and run the same four seeds. I’d look at the second picture first, especially where the petals meet the blue surface.

[Mac instructions and settings](experiment/README.md) · [Image files and checksums](images/index.json) · [Portfolio](https://work.atiliobarreda.com/)
