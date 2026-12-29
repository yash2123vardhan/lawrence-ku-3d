import re,math
D='data/w/'
def pts(s):
    v=list(map(float,s.split())); o=[(v[0],v[1])]
    for i in range(2,len(v)-1,2): o.append((o[-1][0]+v[i],o[-1][1]+v[i+1]))
    return o
def enc(P):
    f=lambda a:str(int(round(a)))
    s=[f(P[0][0]),f(P[0][1])]
    for a,b in zip(P,P[1:]): s+= [f(b[0]-a[0]),f(b[1]-a[1])]
    return ' '.join(s)
base=open('p0_data.js').read()
b1=re.search(r'const B1 = `(.*?)`',base,re.S).group(1)
c=lambda P:(sum(p[0] for p in P)/len(P),sum(p[1] for p in P)/len(P))
ar=lambda P:sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(P,P[1:]+P[:1]))/2
sg=[ar(pts(l.rsplit(':',1)[1]))>0 for l in b1.split('\n')]; print('old outlines counter-clockwise',sum(sg),'of',len(sg)); CCW=sum(sg)>len(sg)/2
old=[c(pts(l.rsplit(':',1)[1])) for l in b1.split('\n')]; old=[o for o in old if o[0]<-1480]
big=[];dup=0;names=[]
for l in open(D+'big.txt').read().rstrip('\n').split('\n'):
    k,n,s=l.split('|'); P=pts(s); P=P if (ar(P)>0)==CCW else P[::-1]; q=c(P)
    if any(math.hypot(q[0]-o[0],q[1]-o[1])<7 for o in old): dup+=1; continue
    lv=k[1:]; k=k[0]
    if n.startswith('University of Kansas') and 'Landscape' in n or n=='Landscape and Construction Building': n='';k='i'
    if n in('Warehouse','Shop Facility','Vehicle Maintenance Shop','Facilities Storage Building','Library Annex','University Press Warehouse','Maintenance & Surplus Property'): k='i'
    if n in('Lied Center of Kansas','University of Kansas Public Safety Building'): k='u'; n=n.replace('University of Kansas ','KU ')
    if n in('Immanuel Lutheran Church','Saint Nicholas Orthodox Church'): k='k'
    if 'Townhomes' in n or n=='Meadowbrook Apartments': k='a'
    # Orchard Corners, 1405 Apple Lane: three-storey blocks around the pool west of Apple Lane
    if k=='a' and -3100<q[0]<-3030 and -585<q[1]<-420: lv='3'
    if k=='a' and -3100<q[0]<-3030 and -585<q[1]<-420: continue  # Orchard Corners: modelled from photos in p6
    if k=='a' and -3020<q[0]<-2985 and -650<q[1]<-435: continue
    big.append(k+n.replace(':','').replace('*','')+('*'+lv if lv else '')+':'+enc(P))
# the row of blocks on the east side of Apple Lane (1400-1420) were drawn as plain rectangles
rows=[];apple=0
for l in open(D+'small.txt').read().rstrip('\n').split('\n'):
    k,v=l.split(':'); x=-3450; out=[]; px=-3450
    for h in v.split(','):
        a=[float(t) for t in h.split()]; x+=a[0]; n=int(k)*25+a[1]; w,d=a[2],a[3]; g=a[4] if len(a)>4 else 0
        if -3015<x<-2985 and -620<n<-440:
            r=math.radians(g); P=[(x+u*math.cos(r)-t*math.sin(r),n+u*math.sin(r)+t*math.cos(r)) for u,t in((-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2))]
            apple+=1; continue
        s=[int(x-px),int(a[1]),int(w),int(d)]+([int(g)] if g else []); px=x; out.append(' '.join(map(str,s)))
    if out: rows.append(k+':'+','.join(out))
# join street pieces end to end
road={}
for l in open(D+'roads.txt').read().rstrip('\n').split('\n'):
    h,s=l.rsplit(':',1); h=re.sub(r'[bt]+$','',h) if h[-1] in 'bt' else h
    road.setdefault(h,[]).extend([pts(x) for x in s.split(',')])
rl=[]
for h,L in road.items():
    ch=True
    while ch:
        ch=False
        for i in range(len(L)):
            for j in range(len(L)):
                if i==j: continue
                for A,B in((L[i],L[j]),(L[i][::-1],L[j]),(L[i],L[j][::-1])):
                    if math.hypot(A[-1][0]-B[0][0],A[-1][1]-B[0][1])<1.6:
                        n=A+B[1:]; L=[x for m,x in enumerate(L) if m not in(i,j)]+[n]; ch=True; break
                if ch: break
            if ch: break
    rl+=[h+':'+enc(P) for P in L]
pk=[re.sub(r'\*','',x) for x in open(D+'pk.txt').read().split(',') if not x.startswith('-1772 402 214')]
def inside(x):
    a=[float(t) for t in x.split()]; r=math.radians(a[4]); hx=(a[2]*abs(math.cos(r))+a[3]*abs(math.sin(r)))/2; hn=(a[2]*abs(math.sin(r))+a[3]*abs(math.cos(r)))/2; return a[0]-hx>-3448 and a[1]-hn>-1508 and a[1]+hn<1478
pk=[x for x in pk if inside(x)]
land=open(D+'land.txt').read().rstrip('\n')
LL=[]
for l in land.split('\n'):
    a,b,q=l.split('|'); P=[(min(max(x,-3444),1280),min(max(n,-1504),1474)) for x,n in pts(q)]; LL.append(a+'|'+b+'|'+enc(P))
land='\n'.join(LL)
nodes='''Munchers Bakery|-1766|455
Empire Pubcade|-1779|491
Leeway Franks|-1674|412
Leeway Butcher Shop|-1685|412
Hillcrest Styling Center|-1696|412
Happy Hour Liquor|-1666|483
Sunflower Pet Supplies|-1668|465
Stoneback Appliance|-1668|455
Lawrence Shirt Factory|-1755|455
Watson's Barbershop|-1722|455
Hillcrest Laundromat|-1708|455
Iowa Massage|-1714|455
Sew Forth Alterations|-1728|455
Beautiful Music Violin Shop|-1734|455
Tortas Jalisco|-1755|481
Junkytown|-1703|455
Color Studio|-1851|427
CopyCo|-3087|986
The Fire Place|-3087|1004
Gateway Auto Service|-2985|986
Doug's Automotive|-2982|1005
The SconeLady's Coffee Shop|-3099|-626
Mediterranean Market|-3082|-626
Flory Optometry|-3060|-626
Salon Citrine|-3093|-626
Kathy's Alterations|-3076|-626
Kwik Shop|-3147|-574
Goodcents Subs|-3128|-540
Everest Liquors|-3128|-531
Orchards Drug|-3128|-497
Jade Garden|-3128|-483
Chops Comics|-3128|-457
Apollo Medical|-3128|-437
Genstler Eye Center|-1753|183
Little Caesars|-2663|912
Lawrence Family Vision|-2868|922
The EyeDoctors|-1658|413
Westlake Ace Hardware|-3466|867'''
js=lambda s:s.replace('\\','\\\\').replace('`','\\`')
o=['// West side to Kasold Drive. Same source and format.']
for n,v in(('B4','\n'.join(big)),('H4','\n'.join(rows)),('RD4','\n'.join(rl)),('SH4',nodes),('LAND4',land)): o.append(f'const {n} = `{js(v)}`;')
o.append(f"MS_.service += ',' + `{open(D+'sv.txt').read().strip().replace(',-2981 -605 3 122 -5 48 -8 18','')}`; MS_.paths += ',' + `{open(D+'pa.txt').read().strip()}`; MS_.parking += ',' + `{','.join(pk)}`;")
open('p0b_west.js','w').write('\n'.join(o)+'\n')
print('buildings',len(big),'dup',dup,'apple east',apple,'house rows',len(rows),'roads',len(rl))
