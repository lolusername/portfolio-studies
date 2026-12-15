# Twelve images, no prompt

An experiment by [Atilio Barreda II](https://work.atiliobarreda.com/)

If I never tell the model what to draw, how much of my work will I recognize?

I fine-tuned an image model on my Mac with twelve images from my portfolio. I left every caption blank. When it came time to make pictures, I left the prompt blank too.

**These are the first four results**, in order and unedited.

<p align="center">
  <a href="images/seeds/01.png"><img src="images/seeds/01.png" width="48.41%" alt="Seed 1. Pale citron highlights pool over translucent blue and lavender forms."></a>
  <a href="images/seeds/02.png"><img src="images/seeds/02.png" width="48.41%" alt="Seed 2. A cluster of copper-pink petals rests on a folded, reflective blue surface."></a><br>
  <a href="images/seeds/03.png"><img src="images/seeds/03.png" width="48.41%" alt="Seed 3. Flat, interlocking green and ochre shapes break into orange and violet along the edges."></a>
  <a href="images/seeds/04.png"><img src="images/seeds/04.png" width="48.41%" alt="Seed 4. A glossy green ridge divides a grid of saturated colors, with a small curled form at its center."></a>
</p>

*Left to right, top to bottom · Seeds [1](images/seeds/01.json), [2](images/seeds/02.json), [3](images/seeds/03.json) and [4](images/seeds/04.json) · 768 × 768 px each*

A **seed** sets the pattern of random noise an image starts from. That was the only thing I changed between these four. None of them started from a particular picture in the portfolio.

## The entire set of twelve

The biggest decision was what to put together. A lime, a landscape and a flower have very little in common as subjects. Look at the highlights, though. In each one, a hard edge gives way to a soft wash of color.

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

Four of these are single frames from motion pieces. Two come from *Flower Field*. The titles and descriptions here are for readers. The model saw numbered files with blank captions.

## How far can twelve images go?

Twelve images were enough for this experiment because I started with a model that could already make pictures. Black Forest Labs had trained [FLUX.2 Klein Base 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B) before I downloaded it. My part was to change what it tended to make when I asked for nothing in particular.

I kept the base model fixed and trained a small add-on called a **LoRA**. During training, the software mixed noise into an encoded version of each picture. The model practiced predicting how to get back toward the picture, and each attempt updated the LoRA. With twenty passes through twelve images, that came to **240 updates**. The adjustments fit in a 46 MiB file I can switch on or off.

### What ran on my Mac

This is a local use of generative AI. Once I had the model and software, I could disconnect from the internet. My Mac did the training and rendered the four pictures. I didn’t send the images to a cloud service to do either job.

The twelve images above were the **entire training set for my LoRA**. I didn’t collect any images from the web for it. The base model has its own, much larger training history. Black Forest Labs [describes some of that process](https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B#responsible-ai-development) without listing every image that went into it.

## A second look

Look at the pink *Flower Field* study, then at **seed 2**. The petal shape is familiar. So is the idea of giving it a surface to sit on. The surface has turned blue and seems to be folding up around it.

In **seed 4**, the rectangular seams of *Colorful Wall* sit behind something that looks like the terrain in *Fake Landscape*. Those are visual connections I can point to. Tracing a particular fold to a single source image would be a guess.

Here’s a way to direct a second round. Swap the two *Flower Field* images for two studies of metal, train again and keep the same four seeds. Would the petals disappear? Would the folds stay?

---

[Run the experiment on a Mac](experiment/README.md) · [Inspect the 16 files and checksums](images/index.json) · [View the portfolio](https://work.atiliobarreda.com/)
