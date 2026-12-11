exec(open('tmp/test03.py').read().split('s=part')[0])
log=[]
# Conservative mounted envelopes. Cabinet coordinates, Bottom of A Z15.6.
for ref,x,y,w,h,z in [('J1',110,62,10,6,6),('J3',36,30,10,6,6),('J4',120,41,11,12,8)]:
 a=rect(x-w/2,y-h/2,15.6,w,h,z)
 for k in ('F01','R01','R02','R03','B01','B02'):
  v=measure(BRepAlgoAPI_Common(a,part(k)).Shape())
  log.append((ref,k,round(v,6)))
print(log)
