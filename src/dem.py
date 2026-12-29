# Ground heights for the model, read from four USGS 3DEP height pictures (square-degree pixels, 240 m = black).
import re,glob,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter,map_coordinates
D='data/dem/'
def tile(f,box,size,rng,crop,adj,sig):
    im=np.array(Image.open(D+f).convert('L')).astype(float); x0,y0=crop; w,h=size; im=im[y0:y0+h,x0:x0+w]; im[:, :2]=im[:,2:3]; im[:,-2:]=im[:,-3:-2]; im[:2]=im[2:3]; im[-2:]=im[-3:-2]
    a,b,c,d=box; px=(c-a)/w; 
    if adj: m=(b+d)/2; b,d=m-h*px/2,m+h*px/2
    return dict(im=gaussian_filter(im,sig),a=a,d=d,px=px,py=(d-b)/h,rng=rng,w=w,h=h)
T=[tile('fine.png',(-95.28199,38.94554,-95.25479,38.96154),(1360,800),90,(20,25),0,2.2),
   tile('main.png',(-95.28199,38.94939,-95.22703,38.97644),(1360,838),90,(20,6),1,1.3),
   tile('west.png',(-95.33540,38.95907,-95.28100,38.99107),(1360,800),100,(20,25),0,1.3),
   tile('sw.png',(-95.2950,38.9380,-95.2746,38.9500),(1360,800),90,(20,25),0,1.4),
   tile('south.png',(-95.28259,38.92140,-95.23499,38.94940),(1360,800),90,(20,25),0,1.4)]
def elev(x,n):
    lon=-95.2420+np.asarray(x,float)/86560; lat=38.9630+np.asarray(n,float)/111010; out=np.full(lon.shape,np.nan)
    for t in T:
        u=(lon-t['a'])/t['px']-.5; v=(t['d']-lat)/t['py']-.5; ok=(u>=2)&(u<=t['w']-3)&(v>=2)&(v<=t['h']-3)&np.isnan(out)
        out[ok]=240+map_coordinates(t['im'],[v[ok],u[ok]],order=1)*t['rng']/255
    return out
if __name__=='__main__':
    chk=[(-95.27668,38.95883,294.483),(-95.26575,38.95655,283.319),(-95.2460,38.9583,301.590),(-95.2464,38.9629,274.602),(-95.2606,38.93,260.535),(-95.2360,38.9720,263.984),(-95.2720,38.96,292.714),(-95.33,38.9755,317.418)]
    for lo,la,z in chk: print('check',lo,la,z,'read',np.round(elev(np.array([(lo+95.242)*86560]),np.array([(la-38.963)*111010])),2))
    L=[]
    for k,x0,n0,c,nx,nn in [('G',-3480,1520,20,241,155),('P',-3460,-180,10,236,135),('K',-1240,480,10,159,157),('W',-8020,1820,20,230,49),('S',-1880,-1480,20,42,156),('Q',-4120,-1480,20,52,46)]:
        X=x0+np.arange(nx)*c; N=n0-np.arange(nn)*c; Z=elev(*np.meshgrid(X,N)); 
        if np.isnan(Z).any():
            j,i=np.where(np.isnan(Z)); print(k,'missing',len(i),X[i.min()],X[i.max()],N[j.max()],N[j.min()])
            from scipy.interpolate import NearestNDInterpolator as I
            g=~np.isnan(Z); J,Q=np.indices(Z.shape); Z=np.where(g,Z,I(np.c_[J[g],Q[g]],Z[g])(J,Q))
        rows=[]
        for r in np.rint(Z/.3048).astype(int):
            o=str(r[0]); a=r[0]
            for h in r[1:]: d=int(np.clip(h-a,-26,25)); a+=d; o+=chr(97+d) if d>=0 else chr(91+d)
            rows.append(o)
        L+=[f'{k} {x0} {n0} {c} {nx} {nn}',','.join(rows)]
    s=open('p0d_campus.js').read(); i=s.index('`'); j=s.index('`',i+1); s=s[:i+1]+'\n'.join(L)+s[j:]
    open('p0d_campus.js','w').write(s); print('bytes',j-i,'->',len('\n'.join(L)))
