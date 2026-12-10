from PIL import Image
import glob
for prefix in ['el','me']:
 fs=sorted(glob.glob('tmp/pdfs/'+prefix+'-*.png'))
 print(len(fs));o=Image.new('RGB',(1220,((len(fs)+3)//4)*219),'#cccccc')
 for i,f in enumerate(fs):
  im=Image.open(f);im.thumbnail((302,216));o.paste(im,(i%4*305,i//4*219))
 o.save('tmp/pdfs/v'+prefix+'.png')