from PIL import Image
import glob
files=sorted(glob.glob('tmp/pdfs/lib-*.png'))
for i in range(3):
 o=Image.new('RGB',(1240,1320),'#ccddee')
 for j,f in enumerate(files[i*6:i*6+6]):
  im=Image.open(f);im.thumbnail((617,437));o.paste(im,((j%2)*620,(j//2)*440))
 o.save('tmp/pdfs/group%d.png'%i)
