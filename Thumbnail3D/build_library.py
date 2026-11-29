"""Build Thumbnail3D for Thumbnail Studio Light Pro.
Put images in source/ named T001.png ... T200.png (order = concepts.py), then: python build_library.py
Creates bg/Txxx.webp (full size, max 1920px), thumbs/Txxx.webp (320px), manifest.json. Requires Pillow."""
import json, pathlib
from PIL import Image
from concepts import G
R=pathlib.Path(__file__).parent; (R/'bg').mkdir(exist_ok=True); (R/'thumbs').mkdir(exist_ok=True)
items=[]
for n,(g,name) in enumerate([(k,nm) for k,_,it in G for nm,_ in it],1):
    tid=f'T{n:03d}'; src=next((p for p in (R/'source').glob(tid+'.*') if p.suffix.lower() in ('.png','.jpg','.jpeg','.webp')),None)
    if not src: continue
    out=R/'bg'/f'{tid}.webp'; th_out=R/'thumbs'/f'{tid}.webp'
    if out.exists() and th_out.exists() and out.stat().st_mtime>=src.stat().st_mtime:
        items.append({'id':tid,'name':name,'group':g,'file':f'bg/{tid}.webp','thumb':f'thumbs/{tid}.webp','focal':0.55}); continue  # incremental: already built
    im=Image.open(src).convert('RGB')
    if im.width>1920: im=im.resize((1920,round(im.height*1920/im.width)),Image.Resampling.LANCZOS)
    im.save(R/'bg'/f'{tid}.webp','WEBP',quality=88,method=6)
    th=im.copy(); th.thumbnail((320,320),Image.Resampling.LANCZOS); th.save(R/'thumbs'/f'{tid}.webp','WEBP',quality=78,method=6)
    items.append({'id':tid,'name':name,'group':g,'file':f'bg/{tid}.webp','thumb':f'thumbs/{tid}.webp','focal':0.55})
used={i['group'] for i in items}
(R/'manifest.json').write_text(json.dumps({'version':1,'groups':[[k,l] for k,l,_ in G if k in used],'items':items},ensure_ascii=False,indent=1),encoding='utf-8')
print(f'{len(items)}/200 backgrounds built')
