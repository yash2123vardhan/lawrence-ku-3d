LMHDEM='\nL -8020 1820 60 15 5\n955eleTdoaaebZbbX,955akjZZheceeaZYV,955cfpicggYaaVaWR,960avembjiRYXSSbO,966ZniodsdTWUSTWN' # heights around LMH Health West Campus
import re
D='data/c/'
dem=[];
for l in open(D+'dem.txt').read().split('\n'):
    if '#' in l: dem.append(l.split('#')[1])
    elif l.strip(): dem.append(l)
ft=[];x=''
for l in open(D+'ft.txt').read().split('\n'):
    if '#' in l:
        h,b=l.split('#')
        if h[0]=='X': x=b
        else: ft.append(b)
b=[]
for l in open(D+'rel.txt').read().strip().split('\n'):
    k,n,c=l.split('|'); lv={'Here Kansas':'6'}.get(n,''); k='a' if n=='Here Kansas' else k
    v=list(map(int,c.split())); P=[(v[0],v[1])]
    for i in range(2,len(v),2): P.append((P[-1][0]+v[i],P[-1][1]+v[i+1]))
    if P[0]==P[-1]: P.pop()
    A=sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(P,P[1:]+P[:1]))/2
    if A<0: P=P[::-1]
    s=[P[0][0],P[0][1]]
    for p,q in zip(P,P[1:]): s+=[q[0]-p[0],q[1]-p[1]]
    print(n or k,round(abs(A)))
    b.append(k+n+('*'+lv if lv else '')+':'+' '.join(map(str,s)))
open('p0d_campus.js','w').write('// Ground heights in feet: U.S. Geological Survey 3D Elevation Program (public domain). Each grid: x of west edge, n of north edge, spacing, columns, rows; then one row per entry, first height followed by steps (a = 0).\nconst DEM = `'+'\n'.join(dem)+LMHDEM+'`;\n// Buildings with courtyards, every campus footpath and every marked crossing. OpenStreetMap, ODbL.\nconst B6 = `'+'\n'.join(b)+'`;\nconst FT_ = `'+','.join(ft)+'`;\nconst XG = `'+x+'`;\n')
