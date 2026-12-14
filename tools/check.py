"""Check the complete generated edition matrix and story continuity anchors."""
from pathlib import Path
from html.parser import HTMLParser
import re
from urllib.parse import urlsplit
import build

class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.links=[]; self.ids=set(); self.selected=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if a.get('id'): self.ids.add(a['id'])
        if tag=='option' and 'selected' in a:self.selected.append(a['value'])
        for key in ('href','src'):
            if a.get(key):self.links.append(a[key])

anchors=['Curious clues, clever creations,','Puzzling passwords and investigations!',"With Riley's inventions and Hammy's nose,","Where their next adventure leads, nobody knows!",'Think it, build it, solve it!','Sounds deliciously suspicious!','Another mystery solved!','Detective Discovery']
report=[]
for folder in sorted((build.ROOT/'transcripts').iterdir()):
    if not folder.is_dir():continue
    counts={}
    for mode in build.MODES:
        counts[mode]=[]
        for length in build.LENGTHS:
            source=(folder/build.source_name(mode,length)).read_text()
            body=source.split('---')[1]
            for anchor in anchors:assert anchor in body,(folder.name,mode,length,anchor)
            assert body.count('Another mystery solved!')==1
            assert body.count('Curious clues, clever creations,')==1
            words=re.sub(r'\[[^\]]*\]|^###.*$|\*\*(NARRATOR|RILEY|HAMMY):\*\*','',body,flags=re.M)
            count=len(words.split());counts[mode].append(count)
            limits={5:(480,850),10:(1100,1650),15:(1650,2300)}
            assert limits[length][0]<=count<=limits[length][1],(folder.name,mode,length,count)
            path=build.DOCS/build.filename(folder.name[7:],mode,length)
            text=path.read_text();p=Page();p.feed(text)
            assert {'length','format','story','theme','cues','larger','smaller'}<=p.ids
            assert p.selected==[str(length),mode],(path,p.selected)
            assert f'data-length="{length}"' in text
        assert counts[mode][0]<counts[mode][1]<counts[mode][2]
    report.append(f'{folder.name[:6]}: voices {counts["voices"]}; single narrator {counts["narrator"]}')
for path in build.DOCS.glob('*.html'):
    text=path.read_text()
    assert '<style>' in text and '<script>' in text
    assert 'rel="stylesheet"' not in text
    assert '<img ' not in text
    assert '<svg ' in text
    p=Page();p.feed(text)
    for target in p.links:
        if not target.startswith(('http:','https:','#','mailto:')):
            assert (path.parent/urlsplit(target).path).is_file(),(path,target)
expected=len(build.catalog)*len(build.LENGTHS)*len(build.MODES)
assert len(list(build.DOCS.glob('*.html')))==expected+1
shelf=(build.DOCS/'index.html').read_text()
for story in build.catalog:
    assert shelf.count('data-story-link="'+story['slug']+'"')==1, story['slug']
print('\n'.join(report))
print(f'PASS: {expected} editions, shelf coverage, correct selected controls, word-count ordering, exact anchors and all local links.')
