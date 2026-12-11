exec(open('tmp/test03.py').read().split('s=part')[0])
d='../../03_SolidWorks/Teclas_7mm/'
tact=read4(d+'TACTSWITCH_original.step')
log=[]
for i,x in enumerate([18,38,58,78,98,119],1):
 f=glob.glob('../TRST6_R04/Piezas/K'+str(i)+'_*')[0];s=read4(f)
 s=cut(s,rect(x-2,55,7.0,4,4,4))
 assert BRepCheck_Analyzer(s).IsValid() and len(list(subs(s,TopAbs_SOLID)))==1
 t=move(rot(rot(tact,(0,0,0),(0,0,1),270),(0,0,0),(1,0,0),180),x+.052,57,14)
 hit=measure(BRepAlgoAPI_Common(s,t).Shape());assert abs(hit)<.001
 w=STEPControl_Writer();w.Transfer(s,STEPControl_AsIs);w.Write(d+os.path.basename(f))
 log.append(str((i,bounds(s).tolist(),round(hit,6))))
open(d+'Control.txt','w').write('\n'.join(log))

