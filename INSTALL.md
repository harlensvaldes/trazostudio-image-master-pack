# TrazoStudio Image Master Pack 0.1.2

**Professional artistic knowledge for AI-powered image generation.**

A self-contained package for producing and reviewing **raster master images** in the visual language of TrazoStudio. It does not require the TrazoStudio application, repository, server, or a `.trazo` project.

## Contents

- `trazostudio-image-master`: resolves drawing style, complexity, color, structural ink, framing, and prompt; generates and inspects a PNG.
- `trazostudio-image-review`: reviews an existing image and distinguishes visual quality from technically verified compatibility.
- An optional PNG canvas adapter adds white margins for an exact aspect ratio without scaling or cropping the original.
- A visual quality reference at `skills/trazostudio-image-master/assets/dwarf-example-9x16.png`. Use it to assess finish, not to copy its subject into unrelated work.

## Installation

Copy both folders from `skills/` into the skills directory documented by your agent. Alternatively, run:

```text
python install.py --dest PATH_TO_SKILLS_DIRECTORY
```

The installer requires an explicit destination and does not overwrite existing skills. Codex can discover project skills in `.agents/skills/`; other agents may use different directories. If an agent has no skills mechanism, load the relevant `SKILL.md` as task instructions and allow access to its relative resources. Automatic selection depends on the agent.

Image creation requires access to **an image generator**. A text-only model can prepare the prompt and review an image supplied to it, but cannot create pixels. Pillow is required only for the optional canvas adapter (`python -m pip install Pillow`).

## Use

Users may write requests in any language. The skills turn the artistic decisions into English instructions for the image generator while preserving any text the user explicitly wants to appear in the illustration exactly as requested.

For example: “Use `trazostudio-image-master` to create a basic Doodle of a medieval dwarf riding an antique bicycle, vertical 9:16, with cel shading.” For an existing image: “Use `trazostudio-image-review` to inspect it.”

Expected output: the original PNG, a format derivative if needed, the effective prompt, measured dimensions, applied style decisions, and review findings. This package does not generate or certify a structural mask, SVG strokes, animation, MP4, or `.trazo` projects. Those operations require a compatible engine and their own tests.

## Provenance

Adapted from the catalogs and policies of `harlensvaldes/trazoStudio` as of 2026-12-07. The canvas adapter code is included without functional changes. Source commit, original versions, incorporated contracts, and distribution version are recorded in `PROVENANCE.json`. The source MIT license is retained in `LICENSE`. The example image was generated for the user's original test and is included only as a local visual reference for this package.
