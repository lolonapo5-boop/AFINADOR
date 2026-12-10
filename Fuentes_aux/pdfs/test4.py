import numpy as np
rng=np.random.default_rng(91)
t=np.arange(1024)/8000
def yin(x):
    d=np.array([np.sum((x[:800]-x[i:i+800])**2) for i in range(1,126)])
    c=np.r_[1,d*np.arange(1,126)/np.maximum(np.cumsum(d),1e-20)]
    for i in range(15,125):
        if c[i]<=c[i-1] and c[i]<c[i+1] and c[i]<.15:
            if 2*i<=124:
                j=min(range(2*i-1,min(125,2*i+2)),key=lambda u:c[u])
                def v(u):
                    return c[u]-(c[u+1]-c[u-1])**2/(8*max(c[u+1]+c[u-1]-2*c[u],1e-9))
                if c[j]<=min(c[j-1],c[j+1]) and v(j)<0.42*v(i) and v(i)-v(j)>.012: i=j
            c=np.r_[0,d]
            return 8000/(i+.5*(c[i-1]-c[i+1])/(c[i-1]+c[i+1]-2*c[i]))
for k in range(5):
    errors=[]
    for m in [40,45,50,55,59,64]:
        for offset in range(-45,46,10):
            f=440*2**((m-69+offset/100)/12)
            for j in range(10):
                a,b,h=rng.uniform(0,2*np.pi,3)
                z=2*np.pi*f*t
                x=np.sin(z+a)
                if k: x=(.12 if k>=3 else 1)*x+.8*np.sin(2*z+b)+(.03 if k>=3 else .4)*np.sin(3*z+h)
                if k: x+=rng.normal(0,.10 if k in (2,4) else .02,len(t))
                est=yin(np.round(x*750))
                errors.append(abs(1200*np.log2(est/f)) if est else np.nan)
    e=np.array(errors)
    print(k,len(e),np.sum(np.isnan(e)),np.nanpercentile(e,[50,95,100]),sum(e<=1),sum(e>50))



