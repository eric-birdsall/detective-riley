# The Adventures of Detective Riley

A simple, mobile-friendly story reader for GitHub Pages. Five complete stories, each in single-narrator and character-voice editions. Includes text-size controls, optional pause cues, light/dark themes and reading-position memory on the same browser/device. No accounts, analytics, third-party scripts or audio.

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
