# The Adventures of Detective Riley

A simple, mobile-friendly story reader for GitHub Pages. Ten complete stories, each in 5-, 10- and 15-minute editions, with single-narrator and character-voice formats at every length. Includes text-size controls, optional pause cues, light/dark themes and reading-position memory on the same browser/device. No accounts, analytics, third-party scripts or audio.

## Content

- `transcripts/`: the ten source Markdown transcripts.
- `docs/`: generated static website, published with GitHub Pages from `main` → `/docs`.
- `tools/build.py`: build with Python 3, no external packages.

Regenerate after editing transcripts:

```sh
python3 tools/build.py
```

Preview:

```sh
python3 -m http.server 8127 --directory docs
```

Only story transcripts are included. Personal profile, original conversations, project instructions and reference archives are deliberately excluded. The published website and repository are public. Reading settings/position are stored only in the visitor's browser; they do not sync between phones.

Scripts are editable family-story drafts. Approximate reading time varies with pace. Scientific references are retained in source transcript production notes, outside spoken text; source attribution is available in this repository.

## Story lengths

Choose the length on the shelf or inside any story. All lengths have complete endings; short editions are condensed authored scripts, and long editions add investigation and character moments. No version is cut off by a word limit or altered reading speed. Times are approximate, depending on the reader. Changing length preserves narration style. Saved progress is separate for each story, style and duration. Existing ten-minute URLs remain valid.

For each story, `5min-parent-recording-v0.1.md` / `15min-parent-recording-v0.1.md` are the labeled editions, and `5min-single-narrator-v0.1.md` / `15min-single-narrator-v0.1.md` are their prose-attribution companions. Original ten-minute source files are unchanged.

Checks: `python3 tools/check.py` and `node --check docs/assets/reader.js`.

## Stories 6–10

Added five standalone science/thinking adventures: Hammy’s Particularly Puzzling Tummy, The Magnificently Magnetic Mystery, The Ridiculously Ridiculous Robot, The Absolutely Absurd Airport Adventure, and The Case of the Bouncing Burping Bubbles. Each has authored 5/10/15-minute editions in both narration styles. Nonspoken source notes stay in each Markdown transcript. No audio is generated. Actual reading times depend on performance pace.
