import re,math
D='data/x/'
rd=lambda f:open(D+f).read().rstrip('\n')
def rect(s):
    x,n,w,d,g=map(float,s.split()); r=math.radians(g); return [(x+u*math.cos(r)-t*math.sin(r),n+u*math.sin(r)+t*math.cos(r)) for u,t in((-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2))]
def pts(s):
    v=list(map(float,s.split())); o=[(v[0],v[1])]
    for i in range(2,len(v)-1,2): o.append((o[-1][0]+v[i],o[-1][1]+v[i+1]))
    return o
def enc(P):
    q=[(round(a),round(b)) for a,b in P]; s=[q[0][0],q[0][1]]
    for a,b in zip(q,q[1:]): s+=[b[0]-a[0],b[1]-a[1]]
    return ' '.join(map(str,s))
ar=lambda P:sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(P,P[1:]+P[:1]))/2
big=[]
for f in('bigW.txt','bigS.txt'):
    for l in rd(f).split('\n'):
        k,n,s=l.split('|'); P=rect(s[1:]) if s[0]=='R' else pts(s)
        if ar(P)<0: P=P[::-1]
        lv=k[1:]; k=k[0]; A=abs(ar(P))
        if 'Church' in n and k!='k' and A>400: k='k'
        if 'Apartment' in n or 'Clinton Place' in n: k='a'
        if re.search('Laborator|Moore Hall|Higuchi|Parker Hall|Botany',n): k='u'
        big.append(k+n.replace(':','').replace('*','')+('*'+lv if lv else '')+':'+enc(P))
def join(L):
    ch=True
    while ch:
        ch=False
        for i in range(len(L)):
            for j in range(len(L)):
                if i==j: continue
                for A,B in((L[i],L[j]),(L[i][::-1],L[j]),(L[i],L[j][::-1])):
                    if math.hypot(A[-1][0]-B[0][0],A[-1][1]-B[0][1])<1.6:
                        L=[x for m,x in enumerate(L) if m not in(i,j)]+[A+B[1:]]; ch=True; break
                if ch: break
            if ch: break
    return L
rl=[]
for f in('roadW.txt','roadS.txt'):
    for l in rd(f).split('\n'):
        h,s=l.rsplit(':',1)
        for P in join([pts(x) for x in s.split(',')]): rl.append(h+':'+enc(P))
pk=[]
for f,ys in(('pkW.txt',(880,1480)),('pkS.txt',(-4560,-1490))):
    for x in rd(f).split(','):
        pk.append(x.replace('*',''))
land='''pitch|Ballfields|-5591 1318 8 -8 105 6 4 44 -10 36 -22 22 -29 11 -47 -5 -9 -106
water||-5333 1169 1 24 40 0 1 -57 14 -26 -57 47 1 12
water||-1355 -3580 10 -12 193 -8 1 118 -202 -9 -2 -89
water||-1432 -2136 45 -2 0 -44 -46 11 1 35
water||-1181 -4397 8 -3 14 18 0 47 -17 6 -11 -11 1 -25 20 -17 -15 -15'''
js=lambda s:s.replace('\\','\\\\').replace('`','\\`')
o=['// 6th Street west to Costco and Iowa Street south to 34th Street. Same source and format.']
for n,v in(('B5','\n'.join(big)),('H5',rd('smallW.txt')),('H6',rd('smallS.txt')),('RD5','\n'.join(rl)),('SH5',rd('nodeW.txt')+'\n'+rd('nodeS.txt')),('LAND5',land)): o.append(f'const {n} = `{js(v)}`;')
o.append(f"MS_.service += ',' + `{','.join(q for q in rd('svW.txt').split(',') if not re.match(r'(-7731 1420|-7728 1179|-7520 1312|-7676 1480|-7643 1480|-7733 1177) ',q))},{rd('svS.txt')}`; MS_.parking += ',' + `{','.join(pk)}`;")
open('p0c_strips.js','w').write('\n'.join(o)+'\n'); print(len(big),'buildings',len(rl),'roads',len(pk),'lots')
