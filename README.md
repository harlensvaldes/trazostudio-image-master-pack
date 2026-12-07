# TrazoStudio Image Master Pack

**Give your AI an artistic mind.**  
Professional artistic knowledge for AI-powered image generation.

Two portable skills help an AI agent turn a simple brief into a raster illustration with character, expression, body acting, composition, and deliberate color. They supply artistic direction and visual review; the agent uses its own image-generation tool to make the image.

Part of the **TrazoStudio — The Visual Storytelling Engine** ecosystem. *Every great story starts with a stroke.*

## Two complementary skills

| Skill | What it does |
| --- | --- |
| **[Image Master](skills/trazostudio-image-master/SKILL.md)** | Directs the artwork, composes an effective prompt, selects illustration and coloring styles, separates structural ink from color, and prepares the canvas. |
| **[Image Review](skills/trazostudio-image-review/SKILL.md)** | Assesses visual quality and consistency, identifies specific defects, and guides focused corrections. |

### Artistic range

Doodle · Toon · Anime · Semi-realistic · Basic and Advanced variants · Uncolored line art · Flat color · Cel Shading · Black structural ink by default, with magenta as an option · Exact aspect-ratio adaptation with white margins.

Artistic quality and expressiveness come first. The Advanced Doodle line-width proportions are design references, not a mathematical veto.

## Selected work

<p>
  <img src="examples/dwarf-preview.webp" alt="Medieval dwarf riding an antique bicycle, basic Doodle and cel shading" width="230">
  <img src="examples/raccoon-preview.webp" alt="Eccentric raccoon detective studying a footprint, Advanced Doodle and cel shading" width="230">
</p>

The dwarf is the approved reference image carried in the package; the raccoon was created with the **0.1.1** portable skills. Both previews are lossless, pixel-identical conversions of earlier work. They are **not** generative validation of 0.1.2. See [example provenance](examples/PROVENANCE.md).

## Quick start

Download the [v0.1.2 ZIP](https://github.com/harlensvaldes/trazostudio-image-master-pack/releases/download/v0.1.2/trazostudio-image-master-pack-0.1.2.zip), then extract and install it into the skills directory documented by your agent:

```text
python -m zipfile -e trazostudio-image-master-pack-0.1.2.zip .
cd trazostudio-image-master-pack-0.1.2
python install.py --dest PATH_TO_YOUR_AGENT_SKILLS_DIRECTORY
```

The installer requires an explicit destination and refuses to overwrite an existing skill. You can also copy the two folders under `skills/` manually. Read [INSTALL.md](INSTALL.md) for requirements and agent-specific guidance.

Try this brief in your own language, or use this example:

> Create an eccentric raccoon detective examining a mysterious footprint with an enormous magnifying glass. Advanced Doodle, Cel Shading, vertical 9:16.

The skills understand requests in any language. They write image-generator instructions in English while preserving any text you explicitly want inside the illustration.

## Requirements and limits

- An AI agent that can use these skill instructions, plus access to an image-generation tool. Compatibility must be checked for each agent and generator.
- Python and Pillow are needed **only** for the optional canvas adapter. The two artistic skills have no TrazoStudio runtime dependency.
- No TrazoStudio installation, server, or access to the original repository is required during use. An external image provider may still require an internet connection.
- Results depend on the agent and generator. Artistic guidance does not guarantee exact line measurements; inspect every output visually.
- The package does not run vector extraction, certify masks, or create `.trazo` projects, SVGs, or animations.

## Distribution

This is the independent **International Edition v0.1.2**. The approved ZIP is published unchanged; its SHA-256 is `f982ce7b722e2949ee0578358e3c0d558339ccd0dac37bc50349f16feca9bf6f`. [SHA256SUMS](SHA256SUMS) covers the approved package files in this repository. [PROVENANCE.json](PROVENANCE.json) records the source commit and incorporated contracts. Image Master Pack has its own version cycle, independent of TrazoStudio Core.

Released under the [MIT License](LICENSE).
