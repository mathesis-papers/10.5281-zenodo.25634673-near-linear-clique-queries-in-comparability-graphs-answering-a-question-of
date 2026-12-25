from itertools import combinations_with_replacement, product
from math import prod
from fractions import Fraction
from bisect import bisect_left, bisect_right

def check(c, extra, k):
    pairs = [(i-1,i+1) for i in range(1,c)] + list(extra)
    n = len(pairs)+2
    def count(a,b):
        return sum(a<=l and r<=b for l,r in pairs)
    def sweep(t):
        starts = [[] for _ in range(c+1)]
        ends = [0]*(c+1)
        for l,r in pairs:
            starts[l].append(r)
            ends[r]+=1
        j=total=0
        f=[]
        for i in range(c+1):
            while j<c and total+ends[j+1]<=t:
                j+=1
                total+=ends[j]
            f.append(j)
            assert i<=j and count(i,j)<=t and (j==c or count(i,j+1)>t)
            for r in starts[i]:
                ends[r]-=1
                total-=int(r<=j)
        x=[0]
        for _ in range(k):
            x.append(f[x[-1]])
        return f,x
    lo,hi=0,n-1
    while hi-lo>1:
        m=(lo+hi)//2
        if sweep(m)[1][-1]==c: hi=m
        else: lo=m
    f,b=sweep(hi)
    a=sweep(lo)[1]
    assert a[k]<c==b[k] and hi>=c//k-1
    cuts=[(c,c)]
    for i in reversed(range(1,k)):
        y=cuts[-1][0]
        x=bisect_left(f,y,a[i]+1,y+1)-1
        assert a[i]<=x<=b[i]
        cuts.append((x,x+1))
    cuts.append((0,0))
    cuts.reverse()
    for (l,u),(v,w) in zip(cuts,cuts[1:]):
        assert u<=v and count(u,v)<=hi<=count(l,w)
    # Extra comparisons are forced
    # precisely when some chain vertex lies strictly between them.
    bounds = [(i-1,i+1) for i in range(c+1)] + list(extra)
    def before(x,y):
        if x<=c:
            return x<y if y<=c else x<=bounds[y][0]
        if y<=c:
            return bounds[x][1]<=y
        return bounds[x][1]<=bounds[y][0]
    intervals = []
    used = set()
    for (l,u),(v,w) in zip(cuts,cuts[1:]):
        inner = {z for z in range(n) if before(u,z) and before(z,v)}
        outer = {z for z in range(n) if before(l,z) and before(z,w)}
        assert inner<=outer and len(inner)<=hi<=len(outer)
        assert not (outer & used)
        used.update(outer)
        intervals.append((inner,outer,{u,v}))
    left = [l for l,u in cuts[:-1]]
    for z,(L,R) in enumerate(bounds):
        i = bisect_right(left,L)-1
        hits = [j for j,(_,outer,_) in enumerate(intervals) if z in outer]
        assert hits == ([i] if i>=0 and R<=cuts[i+1][1] else [])
        if hits:
            assert (z in intervals[i][0]) == (cuts[i][1]<=L and R<=cuts[i+1][0])
    small = max(1,max(len(a) for a,_,_ in intervals))
    for priority,H,direction in ((False,hi,1),(True,small,1),(False,hi,-1),(True,small,-1)):
        result = {x for cut in cuts for x in cut}
        for inner,outer,ends in intervals:
            extras = sorted(outer-inner,key=lambda z:(priority and z not in ends,direction*z))
            piece = inner | set(extras[:H-len(inner)])
            assert len(piece)==H
            result.update(piece)
        assert set(range(c+1))<=result and len(result)>=k*H+2
        for x in result:
            missing=sum(x!=y and not before(x,y) and not before(y,x) for y in result)
            assert missing<=(3*H-1 if priority else 3*H+1)
            assert missing*k<=(3 if priority else 4)*(len(result)-1)
    return hi,small

cases=0
for c in range(2,9):
    keys=[(i,j) for i in range(c) for j in range(i+2,c+1)]
    for m in range(4):
        for extra in combinations_with_replacement(keys,m):
            for k in range(1,c):
                check(c,extra,k)
                cases+=1
print('Small systems passed',cases)
c=629
print('Long systems passed at (h, H)',check(c,[],17),check(c,[(0,100)]*120+[(420,502)]*94,17))

profiles=0
for t in range(1,6):
    for epsilon in (Fraction(1,t+1),Fraction(2,2*t+1),Fraction(1,2*t)):
        assert epsilon*t<1
        for sizes in product(range(1,7),repeat=t):
            m=sum(sizes)
            if sum(x*(x-1) for x in sizes)<=epsilon*m*(m-1):
                assert prod(sizes)*t**t<=m**t
                assert prod(sizes)<=((1-epsilon)/(1-t*epsilon))**t
            profiles+=1
print('Multipartite profiles tested',profiles)
