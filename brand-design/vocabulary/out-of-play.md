# Out of Play — the forbidden aesthetic, named

Not a taste list. Each entry is something that has actually gone wrong, or a documented default
of the image models we use. **The reason matters more than the ban** — a rule you understand
survives a deadline; a rule you don't gets argued away.

Two families: the **model's defaults** (what every image model drifts toward) and **our
specific enemies** (what this brand keeps getting offered and keeps rejecting).

---

## Family 1 — the model's default gravity

Every image model pulls here. Resisting it is most of the job. These words and looks are
blocked at the prompt by `scripts/prompt-lint.py` before they cost anything.

| Out of play | Why |
|---|---|
| **Glossy 3D / octane render look** | Reads as a render, not a photograph. We sell physical, aged, owned objects; a render says the thing doesn't exist. |
| **Impossible rim light** | A second and third source with no plausible origin. Kills the single-source cellar instantly. |
| **Fake bokeh, lens flare, god rays** | Decorative optics standing in for art direction. Our depth comes from falloff into darkness, not from blur stickers. |
| **Wet reflective floor** | The single most recognisable AI-image tell. Nothing in a cellar is wet and mirror-polished. |
| **Centre-framed symmetry** | Produces a catalogue shot with nowhere for copy to live. Breaks the text-safe zone by construction. |
| **Plastic sheen on paper, leather or wood** | Our materials are uncoated, worn and matte. Sheen is the fastest way to make a premium substrate look cheap. |
| **"8k / hyperrealistic / ultra detailed / masterpiece"** | Prompt-lint blocks these outright. They don't describe our look; they describe the model's house style, and they summon all of the above at once. |
| **"Luxury / premium / exclusive / curated" as prompt words** | They steer the model to gold-plated stock imagery. Our premium comes from restraint and material truth. Also on the brand copy ban list. |
| **Baked-in text on a photographic plate** | Always misspelled eventually, and it destroys the reusability the whole scene library exists for. See hard rule 3. |
| **Blank / unbranded labels** | *Amended 2026-08-12.* Bottles are **real**, attached as reference media. A blank label is now the failure, not the safeguard. Small label type still garbles — composite the real PNG back where it is legible. |

## Family 2 — our specific enemies

These are ours. Every one was offered as a reference and cut, and they keep coming back.

| Out of play | Why | Evidence |
|---|---|---|
| **Flat colour panels — especially green** | Named in `do-and-dont.md`. Every candidate in the *palette in the wild* bucket was a green set and every one was cut. Colour used decoratively for its own sake is the opposite of the brand's claim. | `moodboard/reference/README.md` — Macallan × Jing, Range KV, both **Cut** |
| **Pastel gradient backgrounds** | The direct opposite of near-black with steep falloff. | Highland Park trio on pastel sky — **Cut** |
| **Daylight landscapes** | Open daylight has no material richness and no falloff, so there is nowhere for the overlay to sit. | Bluebell wood, bottle-and-pony, river sketching — all **Cut** |
| **Cool grey / cool white sets** | Reads clinical and modern. Our warmth comes from the liquid and the light. Some cool-set references are worth studying for *staging craft* — take the staging, relight it warm. | Macallan Harmony sets — **Partial** or **Cut** |
| **Hard sun against a bright wall** | Flat colour panel plus a second problem: contrast with no falloff. | Dingle on orange wall — **Cut** |
| **Folksy / rustic-charming** | Reads farm shop, not allocated. Rare is communicated through restraint, never through props. | Bottle beside a white pony — **Cut**, "reads folksy, not allocated" |
| **Boxed buttons on the homepage** | "A rectangle with a fill around the words is the fastest way to make a premium page look like a template." Text plus a brass chevron instead. | `brand/composition-and-overlays.md` |
| **Garish discount badges and strikethroughs** | Never on allocated, Vault or trophy bottles. Discounts are quiet and typographic — the Millesima treatment. | `brand/do-and-dont.md` |
| **Oxblood used decoratively** | Its meaning depends entirely on its scarcity. The moment it appears somewhere ordinary it stops meaning anything. | `brand/color-palette.md` |
| **A crest on everything** | Same discipline. A crest on a limited release means something; a crest on everything means nothing. | `brand/illustration-and-badges.md` |
| **Mixing the two illustration systems** | An engraved crest inside a cartoon badge reads as a mistake, in both directions. | `brand/illustration-and-badges.md` — hard rule 6 |
| **Engraved style for UI icons** | The engraved system cannot stay legible at 16–24px. UI icons take its *warmth and weight*, never its ornament — and nothing of the mascot. | `brand/illustration-and-badges.md` |
| **Recolouring a partner mark** | Not ours to alter. Request alternate versions from the supplier. | `decisions/0004` |
| **Hand-authored `<svg>` for a brand asset** | Rule zero. Doesn't match the engraved style, doesn't match the palette, and quietly becomes a fake brand asset the moment someone reuses it. | `specs/image-generation-spec.md` |

## Near-misses worth naming

Not banned — but they are where good work goes wrong, and they need a deliberate call.

- **Solid fills in the engraved system.** The withdrawn amber medallion sticker used one. Keep
  or drop deliberately, not by accident. Open in `docs/UNKNOWNS.md` #10.
- **Pure white instead of parchment.** Pure white on near-black reads harsh and cheap, and it
  clashes with the wordmark's own cream. Body copy is parchment.
- **Grey or brown backgrounds instead of near-black.** Stated explicitly in the generation spec.
  Grey reads as a studio; brown reads as sepia. Neither reads as a cellar.
- **Two-line bottom arcs on a mascot badge.** `wl-sticker-freedom-tastes-better-aged.png` is the
  busiest lettering in the set — it works, but it's the ceiling. Short taglines arc best.
- **A near-miss brand colour.** ΔE around 9 on brass is the one that survives review and then
  reads as a printing defect. `scripts/palette-check.py` exists for exactly this band.

## Adding an entry

An entry earns a place when something was actually rejected. Give it the **reason** and the
**evidence** — a file, a commit, a triage row, or a person and a date. A ban with no reason gets
argued away the first time a deadline is close.
