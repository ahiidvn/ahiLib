"""Build the Thumbnail3D library for Thumbnail Studio Light Pro.
Put generated PNG/JPG files into source/ named T001.png ... T200.png (number = concept order in concepts.py),
then run:  python build_library.py
Output: bg/Txxx.webp (full, 1920px max), thumbs/Txxx.webp (320px), manifest.json. Requires Pillow."""
import json, pathlib
from PIL import Image
from concepts import G
ROOT=pathlib.Path(__file__).parent
(ROOT/'bg').mkdir(exist_ok=True); (ROOT/'thumbs').mkdir(exist_ok=True)
concepts=[(gk,name) for gk,_,items in G for name,_ in items]
items=[]
for n,(group,name) in enumerate(concepts,1):
    tid=f'T{n:03d}'
    src=next((p for p in (ROOT/'source').glob(tid+'.*') if p.suffix.lower() in ('.png','.jpg','.jpeg','.webp')),None)
    if not src: continue
    im=Image.open(src).convert('RGB')
    if im.width>1920: im=im.resize((1920,round(im.height*1920/im.width)),Image.Resampling.LANCZOS)
    im.save(ROOT/'bg'/f'{tid}.webp','WEBP',quality=88,method=6)
    th=im.copy(); th.thumbnail((320,320),Image.Resampling.LANCZOS); th.save(ROOT/'thumbs'/f'{tid}.webp','WEBP',quality=78,method=6)
    items.append({'id':tid,'name':name,'group':group,'file':f'bg/{tid}.webp','thumb':f'thumbs/{tid}.webp','focal':0.55})
used={i['group'] for i in items}
manifest={'version':1,'groups':[[k,label] for k,label,_ in G if k in used],'items':items}
(ROOT/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=1),encoding='utf-8')
print(f'{len(items)}/{len(concepts)} backgrounds built')
