import sys,struct,pathlib,collections
sys.path.insert(0,'photo_lib')
from PIL import Image
import re,xml.etree.ElementTree as ET
from xml.sax.saxutils import escape
root=pathlib.Path(sys.argv[1])
out=pathlib.Path(sys.argv[2])
out.mkdir(exist_ok=True)
src=(pathlib.Path(__file__).parent/'ml-dev/filmos/fos_film.c').read_text(encoding='utf8')
recipes={}
for brand,name,style,vals in re.findall(r'"[^"]+",\s*"([^"]+)",\s*"([^"]+)",\s*"[^"]+",\s*"[^"]+",\s*\d+,\s*\d+,\s*PS_(\w+),\s*((?:-?\d+,\s*){7})',src):
 v=list(map(int,vals.strip().strip(',').split(',')))
 if style=='MONO':v[1:3]=[32767]*2
 recipes[({'STANDARD':129,'LANDSCAPE':131,'MONO':134}[style],*v)]=brand.title()+' '+name

assert len(recipes)==18
for f in sorted(root.iterdir()):
 if f.suffix.lower() not in ('.jpg','.jpeg'):continue
 try:
  im=Image.open(f);e=im.getexif();x=e.get_ifd(34665);b=x[37500];a=im.info['exif'][6:]
  tags={}
  for i in range(int.from_bytes(b[:2],'little')):
   k,t,n,o=struct.unpack_from('<HHII',b,2+12*i)
   if k in (1,160):tags[k]=struct.unpack_from('<'+'h'*n,a,o)
  c,p=tags[1],tags[160]
  meta=(p[10],c[13],c[14],c[42],p[2],p[9],p[13],p[12])

  if e.get(272)!='Canon EOS 6D':continue
  name=escape(recipes[meta])
 except (KeyError,ValueError,IndexError,struct.error,OSError):
  print('Sin coincidencia',f.name);continue
 data=f"""<x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"><rdf:Description rdf:about="" xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:subject><rdf:Bag><rdf:li>Anemoto Film Fotolab</rdf:li><rdf:li>{name}</rdf:li></rdf:Bag></dc:subject><dc:description><rdf:Alt><rdf:li xml:lang="x-default">Receta inferida de MakerNotes de {escape(f.name)}: {name}</rdf:li></rdf:Alt></dc:description></rdf:Description></rdf:RDF></x:xmpmeta>"""
 ET.fromstring(data)
 with (out/(f.stem+'.xmp')).open('x',encoding='utf8') as target:target.write(data)
 print(f.name,name)
