exec(open('tmp/pdfs/trst.py',encoding='utf8').read().split("print('model'")[0])
folder='Referencia_3D/Piezas'
os.makedirs(folder,exist_ok=True)
for key in ['F01','F02','F03','A01','B01','R01','R02','R03','K1','K6','S02','M02','P02','P03','L01','L02','L03']:
 path=folder+'/'+key+'.step'
 save_step(path,[key])
 r=STEPControl_Reader();r.ReadFile(path);r.TransferRoots();assert np.allclose(bounds(r.OneShape()),bounds(parts[key][0]),atol=.005),key
print('OK 17')
