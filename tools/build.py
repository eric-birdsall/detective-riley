from pathlib import Path
import re,html,json,shutil
ROOT=Path(__file__).resolve().parents[1]; DOCS=ROOT/'docs'
def esc(t):return html.escape(t,quote=True)
def inline(t):
 t=esc(t);t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t);t=re.sub(r'\*(.+?)\*',r'<em>\1</em>',t);return t
catalog=[]
for folder in sorted((ROOT/'transcripts').iterdir()):
 if not folder.is_dir():continue
 pages={};title='';n=folder.name[3:6].lstrip('0')
 for mode,filename in [('narrator','single-narrator-parent-recording-v0.1.md'),('voices','10min-parent-recording-v0.1.md')]:
  src=folder/filename;s=src.read_text();title=s.splitlines()[0][2:];body=s.split('---')[1].strip();blocks=[]
  for part in re.split(r'\n\n+',body):
   if part.startswith('### '):blocks.append('<h2>'+esc(part[4:])+'</h2>');continue
   if part.startswith('['):blocks.append('<aside class="cue">'+esc(part.strip('[]'))+'</aside>');continue
   m=re.match(r'\*\*(NARRATOR|RILEY|HAMMY):\*\*\s*(.*)',part,re.S)
   if m:
    speaker,text=m.groups();blocks.append(f'<p class="speech {speaker.lower()}"><span class="speaker">{speaker.title()}</span>'+inline(text).replace('\n','<br>')+'</p>')
   else:blocks.append('<p>'+inline(part).replace('\n','<br>')+'</p>')
  slug=folder.name[7:];name=slug+'-'+mode+'.html';pages[mode]=name
  content='\n'.join(blocks)
  top=f'''<a class="back" href="index.html">All stories</a><p class="eyebrow">DETECTIVE RILEY · STORY {n}</p><h1>{esc(title)}</h1><p class="subtitle">About 10–12 minutes · {'One natural reading voice' if mode=='narrator' else 'Speaker labels for character voices'}</p>'''
  bar='''<div class="toolbar" aria-label="Reading settings"><label class="format-label">Reading style <select id="format"><option value="narrator">Single narrator</option><option value="voices">Character voices</option></select></label><div class="settings"><button id="smaller" aria-label="Smaller text">A−</button><button id="larger" aria-label="Larger text">A+</button><button id="theme" aria-label="Toggle dark mode">Dark mode</button><button id="cues" aria-pressed="true">Pause cues</button></div></div>'''
  foot='<footer><p>Another mystery solved!</p><a href="index.html">Choose another story</a></footer>'
  page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#102a43"><title>{esc(title)} · Detective Riley</title><link rel="stylesheet" href="assets/style.css"><script src="assets/reader.js" defer></script></head><body data-story="{esc(slug)}" data-mode="{mode}"><a class="skip" href="#story">Skip to story</a><header>{top}</header>{bar}<main id="story" tabindex="-1">{content}</main>{foot}</body></html>'''
  (DOCS/name).write_text(page)
 catalog.append({'title':title,'number':n,'pages':pages,'slug':slug})
# Navigation targets are derived only from existing generated files.
(DOCS/'assets/catalog.json').write_text(json.dumps(catalog,ensure_ascii=False))
subtitles=['A snack mystery with picture clues.','A little bridge, a big building challenge.','Follow a missing puddle through the water cycle.','A toy turtle and a very curious race.','A gentle mystery about light and shadows.']
cards=[]
for item,sub in zip(catalog,subtitles):
 cards.append(f'''<a class="card" href="{item['pages']['narrator']}"><span class="number">CASE {item['number'].zfill(2)}</span><h2>{esc(item['title'])}</h2><p>{sub}</p><span class="card-meta">10–12 min · Read story</span></a>''')
(DOCS/'index.html').write_text('''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#102a43"><title>The Adventures of Detective Riley</title><link rel="stylesheet" href="assets/style.css"><script src="assets/reader.js" defer></script></head><body class="shelf"><header><div class="brand-mark" aria-hidden="true">R</div><p class="eyebrow">CURIOUS CLUES. CLEVER CREATIONS.</p><h1>The Adventures of<br>Detective Riley</h1><p class="subtitle">Five little mysteries. One hungry, hilarious partner.<br>Pick a story and settle in together.</p><button id="theme" aria-label="Toggle dark mode">Dark mode</button></header><main id="shelf"><div id="resume"></div><div class="cards">'''+''.join(cards)+'''</div><p class="shelf-note">Start with a single-narrator transcript, or switch to character voices inside any story. Adjust the text size to suit your screen.</p></main><footer><p>Think it, build it, solve it!</p></footer></body></html>''')
(DOCS/'.nojekyll').touch()
print('Built',len(catalog),'stories,',len(catalog)*2,'reading pages and story shelf.')
