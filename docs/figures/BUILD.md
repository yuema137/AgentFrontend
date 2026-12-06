# Figure maintenance

The bilingual overview is a five-node selection map: identify the reader, apply the relevant independent module, then check the result from that reader's perspective. Branches are alternatives, not dependencies or required configuration steps.

## Sources and build

- Edit wording in `specs/overview.en.json` or `specs/overview.zh-CN.json`.
- Edit shared geometry, palette, and primitives in `build.py`.
- Rebuild with `uv run --python 3.12 docs/figures/build.py` from the project root.

The script declares its development-only Pillow and CairoSVG dependencies. Rendering also uses local Cairo, Fontconfig (`fc-match`), DejaVu Sans, and Noto Sans CJK SC fonts. The fonts are measured locally and referenced by family in the SVG; none are downloaded or embedded. These build tools are not needed to use the skills or read the committed figures.

The builder checks actual-language text bounds, card padding, text collisions, canvas margins, connector clearance, and minimum displayed font size before writing SVG files under `out/`. It renders PNG previews at native size, 880px, and 600px into the system temporary directory `agentfrontend-figure-previews/`. Use `--no-preview` to generate SVGs only. Do not commit PNG previews or environment-specific launchers.

Inspect both language renders at 880px and 600px before accepting a change. Confirm that glyphs render, text stays readable, arrows avoid labels, and the independent-module meaning remains clear. Geometry checks do not establish visual quality or browser accessibility. Keep the README image alt text consistent with the diagram's meaning.

## Visual reference

The original rendering follows the visual principles of GonnaTellaLie's README figures, especially `fig4-contribution-flow`: white canvas, navy text and connectors, restrained pale teal/gold/lavender cards, rounded corners, short explanations, and generous space. The local reference was `docs/figures/{theme.toml,components.py,checks.py,build.py}` and its figure specs. No rendering framework or source code was copied into this project.
