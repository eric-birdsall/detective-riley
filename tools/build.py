"""Build every authored reading edition without runtime text truncation."""
from pathlib import Path
import re
import html
import json
import hashlib

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs'
LENGTHS = (5, 10, 15)
MODES = ('narrator', 'voices')
VERSION = hashlib.sha256(Path(__file__).read_bytes() + (DOCS / 'assets/style.css').read_bytes() + (DOCS / 'assets/reader.js').read_bytes()).hexdigest()[:12]

def esc(text):
    return html.escape(text, quote=True)

def inline(text):
    text = esc(text)
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    return re.sub(r'\*(.+?)\*', r'<em>\1</em>', text)

def filename(slug, mode, length):
    # Existing ten-minute links remain valid.
    suffix = '' if length == 10 else f'-{length}'
    return f'{slug}-{mode}{suffix}.html'

def source_name(mode, length):
    if length == 10:
        return 'single-narrator-parent-recording-v0.1.md' if mode == 'narrator' else '10min-parent-recording-v0.1.md'
    return f'{length}min-single-narrator-v0.1.md' if mode == 'narrator' else f'{length}min-parent-recording-v0.1.md'

def render_body(body):
    blocks = []
    for part in re.split(r'\n\n+', body):
        if part.startswith('### '):
            blocks.append('<h2>' + esc(part[4:]) + '</h2>')
        elif part.startswith('['):
            blocks.append('<aside class="cue">' + esc(part.strip('[]')) + '</aside>')
        else:
            match = re.match(r'\*\*(NARRATOR|RILEY|HAMMY):\*\*\s*(.*)', part, re.S)
            if match:
                speaker, text = match.groups()
                blocks.append(f'<p class="speech {speaker.lower()}"><span class="speaker">{speaker.title()}</span>' + inline(text).replace('\n', '<br>') + '</p>')
            else:
                blocks.append('<p>' + inline(part).replace('\n', '<br>') + '</p>')
    return '\n'.join(blocks)

def options(values, selected):
    return ''.join(f'<option value="{value}"' + (' selected' if value == selected else '') + f'>{label}</option>' for value, label in values)

def story_symbol(slug, css_class=''):
    # Keep icons in the document so a failed secondary request cannot hide them.
    svg = (DOCS / 'assets/icons' / (slug + '.svg')).read_text().strip()
    return svg.replace('<svg ', f'<svg class="{esc(css_class)}" width="64" height="64" aria-hidden="true" focusable="false" ', 1)

def head(title):
    # Bundle the tiny assets: in-app browsers may fail or cache separate CSS/icon requests.
    css = (DOCS / 'assets/style.css').read_text()
    javascript = (DOCS / 'assets/reader.js').read_text()
    return f'''<!doctype html><html lang="en" data-version="{VERSION}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#102a43"><title>{esc(title)}</title><style>{css}</style><script>document.addEventListener('DOMContentLoaded', () => {{
{javascript}
}}, {{once: true}});</script></head>'''

catalog = []
for folder in sorted((ROOT / 'transcripts').iterdir()):
    if not folder.is_dir():
        continue
    pages = {}
    slug = folder.name[7:]
    number = folder.name[3:6].lstrip('0')
    for length in LENGTHS:
        pages[str(length)] = {}
        for mode in MODES:
            source = folder / source_name(mode, length)
            text = source.read_text()
            title = text.splitlines()[0][2:]
            body = text.split('---')[1].strip()
            name = filename(slug, mode, length)
            pages[str(length)][mode] = name
            assert (DOCS / 'assets/icons' / (slug + '.svg')).is_file()
            story_icon = story_symbol(slug, 'story-icon')
            style = 'One natural reading voice' if mode == 'narrator' else 'Speaker labels for character voices'
            top = f'<a class="back" href="index.html?v={VERSION}">All stories</a><div class="story-heading-icon">{story_icon}</div><p class="eyebrow">DETECTIVE RILEY · STORY {number}</p><h1>{esc(title)}</h1><p class="subtitle">About {length} minutes · {style}</p>'
            length_options = options([(str(n), f'{n} minutes') for n in LENGTHS], str(length))
            mode_options = options([('narrator', 'Single narrator'), ('voices', 'Character voices')], mode)
            bar = f'''<div class="toolbar" aria-label="Reading settings"><div class="edition-settings"><div class="format-label"><label for="length">Story length</label><select id="length">{length_options}</select></div><div class="format-label"><label for="format">Reading style</label><select id="format">{mode_options}</select></div></div><div class="settings"><button id="smaller" aria-label="Smaller text">A−</button><button id="larger" aria-label="Larger text">A+</button><button id="theme" aria-label="Toggle dark mode">Dark mode</button><button id="cues" aria-pressed="true">Pause cues</button></div></div>'''
            foot = f'<footer><p>Another mystery solved!</p><a href="index.html?v={VERSION}">Choose another story</a><p class="timing-note">Reading times are approximate. Every length includes the complete mystery and ending.</p></footer>'
            page = head(title + ' · Detective Riley') + f'<body data-story="{esc(slug)}" data-mode="{mode}" data-length="{length}"><a class="skip" href="#story">Skip to story</a><header>{top}</header>{bar}<main id="story" tabindex="-1">{render_body(body)}</main>{foot}</body></html>'
            (DOCS / name).write_text(page)
    catalog.append({'title': title, 'number': number, 'pages': pages, 'slug': slug})

(DOCS / 'assets/catalog.json').write_text(json.dumps(catalog, ensure_ascii=False))
subtitles = json.loads((ROOT / 'tools/library-descriptions.json').read_text())
cards = []
for item in catalog:
    subtitle = subtitles[item['slug']]
    cards.append(f'''<a class="card" data-story-link="{item['slug']}" href="{item['pages']['10']['narrator']}?v={VERSION}"><div class="card-top"><span class="number">CASE {item['number'].zfill(2)}</span><span class="card-icon">{story_symbol(item['slug'])}</span></div><h2>{esc(item['title'])}</h2><p>{esc(subtitle)}</p><span class="card-meta"><span class="card-length">10</span> min · Read story</span></a>''')
shelf_length = '<div class="shelf-length"><label for="shelf-length">How much story time?</label><select id="shelf-length">' + options([(str(n), f'{n} minutes') for n in LENGTHS], '10') + '</select></div>'
(DOCS / 'index.html').write_text(head('The Adventures of Detective Riley') + '''<body class="shelf"><header><div class="brand-mark" aria-hidden="true">R</div><p class="eyebrow">CURIOUS CLUES. CLEVER CREATIONS.</p><h1>The Adventures of<br>Detective Riley</h1><p class="subtitle">A shelf of curious mysteries. One hungry, hilarious partner.<br>Pick a story and settle in together.</p><button id="theme" aria-label="Toggle dark mode">Dark mode</button></header><main id="shelf"><div id="resume"></div>''' + shelf_length + '<div class="cards">' + ''.join(cards) + '''</div><p class="shelf-note">Choose 5, 10 or 15 minutes. Each version tells the complete story, with more detail in longer editions. Start with a single narrator, or switch to character voices inside any story. Reading times vary with your pace.</p></main><footer><p>Think it, build it, solve it!</p></footer></body></html>''')
(DOCS / '.nojekyll').touch()
print(f'Built {len(catalog)} stories × {len(LENGTHS)} lengths × {len(MODES)} styles = {len(catalog) * len(LENGTHS) * len(MODES)} reading pages, plus shelf.')
