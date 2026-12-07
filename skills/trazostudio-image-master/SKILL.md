---
name: trazostudio-image-master
description: Create a TrazoStudio-style raster master image without TrazoStudio, resolving illustration style, basic or advanced complexity, coloring, structural ink, prompt, format, and visual review. Does not create .trazo projects or certify vectorization.
metadata:
  version: "0.1.2"
---

# TrazoStudio Image Master

Produce a visually strong PNG from the user's brief with the image generator available in the environment. This skill works without the TrazoStudio application. Keep **drawing style**, **basic or advanced complexity**, **color treatment**, and **format** as independent decisions. Understand briefs in any language; never require the user to write in English.

1. Identify the subject, action, pose, expression, constraints, aspect ratio, and intended use. Preserve every explicit user decision. When a catalog style is requested, read the [illustration styles](references/illustration-styles.json). For Doodle, also read the [Doodle direction](references/doodle.md), including its Advanced Doodle policy when applicable. Do not equate Doodle with the basic variant or infer color from the drawing style.
2. Read the [coloring styles](references/coloring-styles.json) and [color and ink policy](references/color-and-ink.md). Without a color request, use the technical profile `sin-color`; cel shading uses the technical image mode `ilustracion-color`. Structural ink defaults to black unless the user specifies otherwise. Reserve the effective ink detection band for structural contours. These rules guide source-image creation; only a test with the actual detector can establish compatibility.
3. Compose a self-contained **English** image-generator prompt covering subject and acting, composition, style, variant, color, ink, and visible constraints. Preserve verbatim any text the user explicitly wants drawn in the image, regardless of its language. Read [composition and format](references/composition-and-format.md) for aspect-ratio, publication, or canvas-adaptation requirements. Do not send unsupported parameters to the generator or claim an exact resolution before inspecting the output.
4. Generate at the highest useful resolution the available tool supports. Preserve the original file. Inspect the complete image and critical regions; use the [review checklist](../trazostudio-image-review/SKILL.md) if that skill is installed, or the brief review below. Adjust and regenerate only to correct observed defects. Never silently change a user constraint.
5. If the output misses the requested aspect ratio, prefer asking the generator for that ratio. When that is unavailable and white margins are acceptable, use the [optional canvas adapter](scripts/canvas_adapter.py) to center the PNG without scaling or cropping. It requires Python and Pillow. Keep both files and record their dimensions and hashes.

## Brief review

Check that the subject, objects, action, and expression are recognizable; framing does not crop important parts; silhouette and overlaps read clearly; important contours are continuous and visible; and the requested color appears without inappropriate texture or gradients. In `cel-shading`, shadows and highlights have defined boundaries and a coherent light direction, without ink contours added solely for tonal changes. In the basic variant, reduced detail must not reduce personality.

Deliver the PNG, effective prompt, actual dimensions, applied decisions, and remaining defects. Mark any mask, vectorization, or animation outcome **not verified** unless it was tested with the corresponding engine. The [example image](assets/dwarf-example-9x16.png) illustrates finish quality; do not reuse its subject for unrelated briefs.
