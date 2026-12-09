import pathlib,zipfile,io,urllib.request,hashlib,json
root=pathlib.Path(__file__).parent
delta=b''.join(p.read_bytes() for p in sorted((root/'parts').glob('*.part')))
url='https://github.com/rinatshaydullov-netizen/denmily/releases/download/denmily-pack-2026-11-29/DENMILY_astral_starwings.zip'
base=urllib.request.urlopen(url).read()
assert hashlib.sha256(base).hexdigest()=='2f2e1a52e23345664429f216f692975399bb932bb74b4310efdee1c2a12564b3'
with zipfile.ZipFile(io.BytesIO(base)) as a,zipfile.ZipFile(io.BytesIO(delta)) as b:
    entries={n:a.read(n) for n in a.namelist() if not n.endswith('/')}
    entries.update({n:b.read(n) for n in b.namelist()})
meta=json.loads(entries['pack.mcmeta'])
for e in meta['overlays']['entries']:
    if e['directory']=='denmily_opal_26_2':e['max_format']=[97,1]
meta['overlays']['entries'].append({'min_format':[97,1],'max_format':[97,1],'directory':'denmily_opal_26_3'})
prefix='denmily_opal_26_2/'
for n,payload in list(entries.items()):
    if n.startswith(prefix):entries[n.replace(prefix,'denmily_opal_26_3/',1)]=payload
atlas_path='denmily_abyss_26_3/assets/minecraft/atlases/armor_trims.json'
fallback='denmily_abyss_26_2/assets/minecraft/atlases/armor_trims.json'
atlas=json.loads(entries.get(atlas_path,entries[fallback]))
opal=json.loads(entries[prefix+'assets/minecraft/atlases/armor_trims.json'])
atlas['sources'].extend(s for s in opal['sources'] if any('denmily_opal:' in t for t in s.get('textures',[])))
entries['denmily_opal_26_3/assets/minecraft/atlases/armor_trims.json']=json.dumps(atlas).encode()
entries['pack.mcmeta']=json.dumps(meta).encode()
# Use an explicit source palette matching our eight grayscale values.
import struct,zlib
def png_palette():
    row=b'\\x00'+b''.join(bytes([v,v,v,255]) for v in [224,192,160,128,96,64,32,0])
    def chunk(t,d):return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
    return b'\\x89PNG\\r\\n\\x1a\\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',8,1,8,6,0,0,0))+chunk(b'IDAT',zlib.compress(row))+chunk(b'IEND',b'')
for overlay in ['denmily_opal_26_2','denmily_opal_26_3']:
    entries[overlay+'/assets/denmily_opal/textures/trims/color_palettes/source.png']=png_palette()
    path=overlay+'/assets/minecraft/atlases/armor_trims.json'
    atlas=json.loads(entries[path])
    for source in atlas['sources']:
        if any('denmily_opal:' in t for t in source.get('textures',[])):
            source['palette_key']='denmily_opal:trims/color_palettes/source'
    entries[path]=json.dumps(atlas).encode()
    path=overlay+'/assets/denmily_opal/lang/ru_ru.json'
    lang=json.loads(entries[path])
    lang['trim_pattern.denmily_opal.pearl_lake']='Перламуткр'
    entries[path]=json.dumps(lang,ensure_ascii=False).encode()
# Bake the exact preview colors and register explicit sprites.
from PIL import Image
colors=[(255,242,250,255),(245,183,221,255),(218,164,244,255),(177,174,245,255),(139,199,250,255),(128,226,214,255),(190,235,181,255),(255,222,169,255)]
mapping=dict(zip([224,192,160,128,96,64,32,0],colors))
for overlay in ['denmily_opal_26_2','denmily_opal_26_3']:
    path=overlay+'/assets/minecraft/atlases/armor_trims.json'
    atlas=json.loads(entries[path])
    atlas['sources']=[s for s in atlas['sources'] if not any('denmily_opal:' in t for t in s.get('textures',[]))]
    for kind in ['humanoid','humanoid_leggings']:
        resource='denmily_opal:trims/entity/'+kind+'/pearl_lake'
        name=overlay+'/assets/denmily_opal/textures/trims/entity/'+kind+'/pearl_lake.png'
        image=Image.open(io.BytesIO(entries[name])).convert('RGBA')
        image.putdata([mapping.get(px[0],px) if px[3] else px for px in image.getdata()])
        buffer=io.BytesIO();image.save(buffer,format='PNG')
        for suffix in ['', '_milik']:
            entries[name.replace('.png',suffix+'.png')]=buffer.getvalue()
            atlas['sources'].append({'type':'minecraft:single','resource':resource+suffix,'sprite':resource+suffix})
    entries[path]=json.dumps(atlas).encode()
out=pathlib.Path('DENMILY_resource_pack_PearlGarden_v1.2.5.zip')
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for n,payload in entries.items():z.writestr(n,payload)
with zipfile.ZipFile(out) as z:assert z.testzip() is None
sha=hashlib.sha1(out.read_bytes()).hexdigest()
pathlib.Path('RESOURCE_PACK_SHA1_v1.2.5.txt').write_text(sha+'  '+out.name+'\n')
print(sha)
