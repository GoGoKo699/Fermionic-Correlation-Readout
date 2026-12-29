from math import ceil
from collections import Counter

def height(x, a, d):
    return min((x-a)%(2*d), (a-x)%(2*d))

for d in range(1, 22):
    for x in range(2*d):
        layers=[]
        for a in range(0,2*d,2):
            y,z=height(x,a,d),height(x+1,a,d)
            assert abs(y-z)==1
            layers.append(max(y,z))
        assert sorted(layers)==list(range(1,d+1))
    for x in range(2*d):
        h=[height(i,0,d) for i in range(x,x+6*d+1)]
        for R in range(1,len(h)):
            troughs=sum(h[i]==0 for i in range(1,R))
            sinks=sum(h[i]==d for i in range(1,R))+(h[0]>h[1])+(h[R]>h[R-1])
            assert sinks==troughs+1 and sinks<=ceil(R/(2*d))+1
assert max(height(0,0,2),height(1,0,2))==max(height(0,1,2),height(1,1,2))==1
print("Even offsets use every layer exactly once. Endpoint and report counts pass through D=21.")

# Greedy assignment with repeated and on-site intervals.
for width in [1,2,4,8]:
    jobs=sorted((a,b) for a in range(10) for b in range(a,10)
                for _ in range(1+(b-a)**2//9))
    shots=[]
    for a,b in jobs:
        for sites,load in shots:
            if {a,b}.isdisjoint(sites) and (a==b or load[a]<width):
                break
        else:
            sites,load=set(),Counter()
            shots.append((sites,load))
        sites.update([a,b])
        load.update(range(a,b))
        assert max(load.values(),default=0)<=width
    ends=Counter(x for a,b in jobs for x in {a,b})
    loads=Counter(x for a,b in jobs for x in range(a,b))
    assert len(shots)<=1+2*max(ends.values())+ceil(max(loads.values())/width)
    print("width",width,"shots",len(shots))
