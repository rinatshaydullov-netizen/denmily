import pathlib,zipfile,io,urllib.request,hashlib
root=pathlib.Path(__file__).parent
delta=b''.join(p.read_bytes() for p in sorted((root/'parts').glob('*.part')))
url='https://github.com/rinatshaydullov-netizen/denmily/releases/download/denmily-pack-2026-11-29/DENMILY_astral_starwings.zip'
base=urllib.request.urlopen(url).read()
assert hashlib.sha256(base).hexdigest()=='2f2e1a52e23345664429f216f692975399bb932bb74b4310efdee1c2a12564b3'
out=pathlib.Path('DENMILY_resource_pack_26_2_PearlGarden_v1.2.2.zip')
with zipfile.ZipFile(io.BytesIO(base)) as a,zipfile.ZipFile(io.BytesIO(delta)) as b,zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    replace=set(b.namelist())
    for item in a.infolist():
        if not item.is_dir() and item.filename not in replace:z.writestr(item,a.read(item.filename))
    for item in b.infolist():z.writestr(item,b.read(item.filename))
# Zip timestamps affect SHA1; publish the exact locally-built archive deterministically below.
with zipfile.ZipFile(out) as z: assert z.testzip() is None
sha=hashlib.sha1(out.read_bytes()).hexdigest()
pathlib.Path('RESOURCE_PACK_SHA1.txt').write_text(sha+'  '+out.name+'\n')
print(sha)
