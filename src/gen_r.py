# Real building outlines (FEMA USA Structures / ORNL, public domain, October 2025 imagery) -> rectangles in each building's own frame
import json,math
M=json.load(open('data/usa_structures_west.json'))+json.load(open('data/usa_structures_sw.json'))
def P(r):
    x,y=r[0]; o=[(x,y)]
    for d in r[1:]:
        x+=d[0]; y+=d[1]; o.append((x,y))
    if o[-1]==o[0]: o=o[:-1]
    return [((-95.34+a*3e-6+95.242)*86560+1.0,(38.92+b*3e-6-38.963)*111010+2.8) for a,b in o]
area=lambda p: abs(sum(p[i][0]*p[i-1][1]-p[i-1][0]*p[i][1] for i in range(len(p))))/2
def inp(p,x,y):
    c=False; j=len(p)-1
    for i in range(len(p)):
        if (p[i][1]>y)!=(p[j][1]>y) and x<(p[j][0]-p[i][0])*(y-p[i][1])/(p[j][1]-p[i][1])+p[i][0]: c=not c
        j=i
    return c
def cl(v,t):
    v=sorted(v); g=[[v[0]]]
    for a in v[1:]:
        if a-g[-1][-1]<t: g[-1].append(a)
        else: g.append([a])
    return [sum(q)/len(q) for q in g]
out=[]; n=0; err=[]
for c,R in M:
    p=P(R[0]); A=area(p)
    if A<30: continue
    sx=sy=0
    for i in range(len(p)):
        a,b=p[i-1],p[i]; L=math.dist(a,b); t=math.atan2(b[1]-a[1],b[0]-a[0]); sx+=L*L*math.cos(4*t); sy+=L*L*math.sin(4*t)
    g=math.atan2(sy,sx)/4; ca,sa=math.cos(g),math.sin(g)
    cx=sum(a for a,_ in p)/len(p); cy=sum(b for _,b in p)/len(p)
    q=[((x-cx)*ca+(y-cy)*sa,-(x-cx)*sa+(y-cy)*ca) for x,y in p]
    U=cl([u for u,_ in q],1.3); V=cl([v for _,v in q],1.3)
    if len(U)<2 or len(V)<2: continue
    nu,nv=len(U)-1,len(V)-1
    I=[[inp(q,(U[i]+U[i+1])/2,(V[j]+V[j+1])/2) for i in range(nu)] for j in range(nv)]
    cov=[[False]*nu for _ in range(nv)]; rs=[]
    while len(rs)<8:
        best=None
        for j0 in range(nv):
            for i0 in range(nu):
                if not I[j0][i0]: continue
                im=nu
                for j1 in range(j0,nv):
                    i1=i0
                    while i1<im and I[j1][i1]: i1+=1
                    im=i1
                    if im==i0: break
                    new=sum((U[i+1]-U[i])*(V[j+1]-V[j]) for j in range(j0,j1+1) for i in range(i0,im) if not cov[j][i])
                    al=(U[im]-U[i0])*(V[j1+1]-V[j0])
                    if best is None or (new,al)>best[0]: best=((new,al),i0,im,j0,j1+1)
        if not best or best[0][0]<7: break
        _,i0,i1,j0,j1=best; rs.append(((U[i0]+U[i1])/2,(V[j0]+V[j1])/2,U[i1]-U[i0],V[j1]-V[j0]))
        for j in range(j0,j1):
            for i in range(i0,i1): cov[j][i]=True
    if not rs: continue
    ca_=sum((U[i+1]-U[i])*(V[j+1]-V[j]) for j in range(nv) for i in range(nu) if cov[j][i]); err.append(abs(ca_-A)/A)
    k={'Res':'r','Com':'c','Edu':'e','Ass':'s','Gov':'c','Ind':'c','Uti':'c'}[c]
    out.append(f"{k}{cx:.1f} {cy:.1f} {math.degrees(g):.0f} {A:.0f}|"+'|'.join(' '.join(f'{v:.1f}'.rstrip('0').rstrip('.') for v in r) for r in rs)); n+=1
err.sort(); print(n,'buildings; area error median %.1f%%, 95th %.1f%%'%(err[len(err)//2]*100,err[int(len(err)*.95)]*100))
open('p0e_real.js','w').write('// Building outlines west of Iowa Street: FEMA and Oak Ridge National Laboratory, USA Structures (public domain), traced from October 2025 imagery.\n// kind, x, n, rotation, area | rectangles (u v w d) in the building\'s own frame\nconst RB = `'+'\n'.join(out)+'`;\n')
