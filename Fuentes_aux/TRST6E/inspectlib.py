import olefile,glob,json,sys,pathlib,re,struct
root=pathlib.Path('C:/BIBLIOTECA/AltiumLib')
db=json.load(open('tmp/TRST6E/lib.json',encoding='utf8'))
rows={r['Part Number']:r for ls in db.values() for r in ls}
for key in sys.argv[1:]:
 if key in rows:files=[root/rows[key][k+' Path'] for k in ['Library','Footprint']]
 else:files=list(root.rglob(key))
 for f in files:
  print(f)
  if not f.is_file():continue
  with olefile.OleFileIO(f) as o:
   for item in o.listdir():
    if item[-1]!='Data' or item[0]=='Library':continue
    b=o.openstream(item).read()
    print(item,len(b),'STEP',len([p for p in o.listdir() if p[0]=='Library' and p[1]=='Models' and p[-1].isdigit()]))
    if f.suffix.lower()=='.schlib':
     i=0
     while i<len(b)-3:
      n=int.from_bytes(b[i:i+3],'little');flag=b[i+3];s=b[i+4:i+4+n];i+=4+n
      if flag:print(s.hex(' ') if 'TACT' in key else repr(s[:85]))
    else:print(b[:120].hex(' '))