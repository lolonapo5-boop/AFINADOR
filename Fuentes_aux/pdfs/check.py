from PIL import Image
import glob,pypdf
for a in ['01','02']:
 pdf=pypdf.PdfReader(glob.glob('output/pdf/'+a+'*rev01.pdf')[0])
 print(a,len(pdf.pages),sum(len(p.get('/Annots',[])) for p in pdf.pages))
 for i in range(2):
  out=Image.new('RGB',(1050,994),'#bbbbaa')
  for j,n in enumerate(sorted(glob.glob('tmp/pdfs/'+a+'-*.png'))[6*i:6*i+6]):
   im=Image.open(n);im.thumbnail((348,495));out.paste(im,((j%3)*350,(j//3)*497))
  out.save('tmp/pdfs/s'+a+str(i)+'.png')
