# Negative Prompts

The standing suppressions. Cheap, and they run before you spend — which makes this the
highest-ROI file in the generation layer. Every entry exists because of a documented default of
the models we use or a documented rejection of ours; `vocabulary/out-of-play.md` carries the
reasons.

`scripts/prompt-lint.py` checks the required terms are present and refuses the generation if
they aren't.

---

## Standing negative — every track, every prompt

```
no watermark, no signature, no border artifacts, no cropped subject,
no extra limbs, no duplicated objects
```

## Track P — photographic

Append to the standing negative. **All of it, every time.**

```
no text, no lettering, no words, no numbers, no labels, no logos, no signage,
no branded packaging,
no rim light, no lens flare, no god rays, no bokeh balls, no volumetric haze,
no wet reflective floor, no mirror surfaces, no glossy 3D render, no CGI look,
no second light source, no studio fill, no seamless white background,
no centred symmetry, no cluttered frame,
no daylight, no blue sky, no green foliage, no pastel gradient, no flat colour panel
```

Four groups, four different failures:

| Group | What it stops |
|---|---|
| **Text and branding** | Hard rule 3. Generated labels are always wrong; baked copy destroys the reusability the scene library exists for. |
| **Optical slop** | Rim light, flare, bokeh balls — decorative optics standing in for art direction. Our depth comes from falloff into darkness. |
| **Surface slop** | Wet floors and mirror finishes are the most recognisable AI tell, and nothing in a cellar is mirror-polished. |
| **Our named enemies** | Daylight, green, pastel, flat colour panels. Every one of these arrived as a found reference and was cut. |

**`no second light source` and `no studio fill` are doing the most work.** A second fill is the
single most common way a plate goes wrong, and it costs the falloff that *is* the text-safe zone.

## Track E — engraved vector

```
no fills, no solid shapes, no gradients, no drop shadows, no faux emboss,
no photographic elements, no cel shading, no cartoon style, no mascot,
no third colour, no mixed line weights,
no misspelled text, no invented text
```

`no cartoon style, no mascot` enforces hard rule 6 from the engraved side. `no mixed line
weights` is what stops engraved pastiche looking fake.

## Track M — mascot badge

```
no engraved line art, no banknote etching, no crest, no heraldry,
no flat vector, no minimal flat design,
no photographic elements,
no misspelled text, no invented text, no extra lettering,
no alternate mascot, no different character
```

`no engraved line art, no crest, no heraldry` enforces hard rule 6 from the mascot side.

`no alternate mascot, no different character` is a real failure mode: without a style reference
the model invents a *different* eagle each run, and a drifting mascot reads as a knock-off of
our own set. The negative helps; **the style reference is what actually fixes it.**

## Required terms — enforced by prompt-lint

A prompt missing any of these for its track is refused before it costs anything.

| Track | Required in the negative |
|---|---|
| **photographic** | `text` · `watermark` · `logo` · `signature` · `rim light` · `second light source` |
| **engraved** | `watermark` · `signature` · `fills` · `gradients` · `cartoon` |
| **mascot** | `watermark` · `signature` · `engraved` · `misspelled` |

Note `logo` is required in the **photographic** negative and absent from the other two — the
engraved and mascot tracks legitimately render brand marks and wordmarks as part of the form.
Suppressing `logo` there would fight the asset.

## Model notes

**`marketing_studio_image`** — tuned for product and marketing photography, so it leans clean,
lit and commercial. The falloff and anti-fill clauses matter more here than on a general model.
Accepts reference media; use it.

**`recraft_v4_1` (`model_type: "vector"`)** — returns true vector paths, which is what a print
shop needs for die-cutting. Pass the palette as the `colors` field rather than describing it;
prose colour is markedly less reliable than the structured field.

**`gpt_image_2`** — renders lettering more reliably than most, which is exactly why the mascot
track can exist. It is still not a typesetter: **a confident, well-formed misspelling is its
characteristic failure**, and it is unreadable as an error precisely because it looks finished.
Always pass a style reference; always OCR the result.

## What NOT to put in a negative

- **Palette colours.** `no green` on a plate with an oak-and-amber scene can push the whole
  frame cold. Fix colour with the positive prompt and `palette-check.py`, not by banning hues —
  except where a colour is a named enemy (flat green panels, pastel), which is why those entries
  are phrased as *panels* and *gradients* rather than as hues.
- **Anything you actually want less of rather than none of.** A negative is binary. "Less
  clutter" belongs in the positive as `comp-negative-space-majority`.
- **Long tails of synonyms.** Past roughly thirty terms, negatives start competing with the
  positive prompt for attention. Every list above is deliberately short.
