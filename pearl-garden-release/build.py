import pathlib,zipfile,io,urllib.request,hashlib,json,base64
url='https://github.com/rinatshaydullov-netizen/denmily/releases/download/pearl-garden-2026-12-09/DENMILY_resource_pack_PearlGarden_v1.2.5.zip'
base=urllib.request.urlopen(url).read()
assert hashlib.sha1(base).hexdigest()=='62c68fe4bdd9a0d02e7a1a2077532fe4b065f1f1'
with zipfile.ZipFile(io.BytesIO(base)) as z:files={n:z.read(n) for n in z.namelist() if not n.endswith('/')}
before=dict(files)
full=base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAEAAAAAgCAYAAACinX6EAAACE0lEQVR4nGNkGEDgFhj7H8a2tHPCqqaxMJGRYTgDt8DY/8gBQW/AyDBIACgQdi6cy9BzFbt8qSUb47AOgP+ffv1v/HCH4VBWE5jPwsqKoWbX+sVUdy8TwyABjHyIGN67bBEDKDWAMDLoPv7r/7ANABCw47zPAAdv1jPQAzAxDEbwZj1DI4suAyhL7Oz1AQtxcvMO/wBw/PwFTLsXbwGnBhD2rtiF4vn/91ZSNRuwMAxS0JG2goGFlQ3M/v3rJwMrG/vwTwGNLLoMHFzcYI+DCsCtc6aDPQ7CoECAqRm2AQADWzvcGG5v+gXGG5rsGTi5uBlEJWUZaAGYaGIqAwNDeccskvNqg5wWIyi2bx/zZlhm9wiMQWx2Tm64GlC5UN8///+wTQGcXNwMrad74IVg3aFGmtrHQiuDOdgxW3KkgIUtp8E0KPZ/fv/KwC8kCq8pDjIMgQD48fM3WfpAHl7QXAXn5/XOYGAQEKKK2XTNAhxkpgAOTi68LUFwTUFh6hrUZcDMjjJG5JbgpHhxhl8/f4AxLQATTUylMJlmzHoILwTzFr5kYGPnAGMQAIlRMwuwMNAIUJJMBQQEGA4ueQX2qJAAZh+AmlmAhWEQgs6KNEbQ+ACIXTFtAVychwa1ABMDjcCLl68p0g9rCXaE8YNjHDnWh0QtQClQi+FhhLUEaVkLjIJRMApGwSgYBaNgFIwChhEKAJHqrrsh9VY2AAAAAElFTkSuQmCC')
trim=base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAEAAAAAgCAYAAACinX6EAAABN0lEQVR4nO2WsUoDQRCG/10WISDp0lpYpAj4ADaB2N4DCJLXsD9rfY6A1YGQ1sIieQJtIgppTSFqdc3KrDndHLnu9hh354PhuLstdv6dnfkBIW0UGGE/SnvzuP/f5ekBq70GST5fP1l0jAYTVP/vhEmMKvw118vd96gEIMa9V/yyKdAFBhzZFLgyJ8D7M+zLrVXH58HuvwYjJp9f7kkJUzVQ1JMnQeKvAABng6yTrq/BCFf2W/Y1wfqa6ATwy3x1V4Ki7ZJnfQXyo5Er+9Uiw2y8dt8uHrLmSRGbABXD6aG6f5u7kx9Of0QJhcE/a4LVpIhaAOs1P98hhkCDKw1OsO0pYJC4EzRgCCVcNUE12E0+iSmQrBP0aXKCbU8BDaZ05QQ1mEJmiNwgucKQU0AQBEEQBEFAonwDVSOAlzdGRoUAAAAASUVORK5CYII=')
files['assets/denmily_opal/equipment/pearl_elytra.json']=json.dumps({'layers':{'wings':[{'texture':'denmily_opal:pearl_elytra','use_player_texture':False}]}}).encode()
files['assets/denmily_opal/textures/entity/equipment/wings/pearl_elytra.png']=full
for overlay in ['denmily_opal_26_2','denmily_opal_26_3']:
    atlaspath=overlay+'/assets/minecraft/atlases/armor_trims.json'
    atlas=json.loads(files[atlaspath])
    for suffix in ['', '_milik']:
        sprite='denmily_opal:trims/entity/wings/pearl_lake'+suffix
        files[overlay+'/assets/denmily_opal/textures/trims/entity/wings/pearl_lake'+suffix+'.png']=trim
        atlas['sources'].append({'type':'minecraft:single','resource':sprite,'sprite':sprite})
    files[atlaspath]=json.dumps(atlas).encode()
for n,b in before.items():
    if '/textures/' in n:assert files[n]==b,'Existing texture modified: '+n
out=pathlib.Path('DENMILY_resource_pack_PearlGarden_v1.2.6.zip')
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for n,b in files.items():z.writestr(n,b)
sha=hashlib.sha1(out.read_bytes()).hexdigest()
pathlib.Path('RESOURCE_PACK_SHA1_v1.2.6.txt').write_text(sha+'  '+out.name+'\n')
print(sha)
