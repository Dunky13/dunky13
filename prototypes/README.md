# Profile README prototypes

Five candidate profile pages. Each renders as a normal README on GitHub, so open one to see it with the GitHub sanitizer and your current theme. Switch your GitHub theme to see the dark variant.

1. [Terminal session](01-terminal/README.md): the page reads as one shell session, with a typewriter hero and command-output cards.
2. [The Dunky13 Gazette](02-gazette/README.md): a newspaper front page with Hikyo as the lead story.
3. [Control plane](03-control-plane/README.md): an ops dashboard with stat tiles, service cards and a deploy log.
4. [Day / Night](04-day-night/README.md): light and dark show different content, not only different colours.
5. [Circuit board](05-circuit/README.md): a PCB hero with traces to Hikyo, AJQ and Kanarie, plus datasheets and a bill of materials.

## How it works

- GitHub strips `style`, `<style>` and `class` from Markdown, so all styling lives in SVG files shown as images. Links sit on `<a>` elements around those images and in the Markdown text.
- Each SVG in `*/src/` holds a light and a dark palette. `python3 build.py` writes `*/assets/<name>-light.svg` and `-dark.svg`, and each README picks one with `<picture>`, which follows the viewer's GitHub theme.
- Facts and links come from [CONTENT.md](CONTENT.md). Recheck its counts before publishing.

## Publishing one

Copy the chosen `NN-name/README.md` to the repository root, move or copy its `assets/` folder alongside it, and keep the `assets/…` paths as they are.
