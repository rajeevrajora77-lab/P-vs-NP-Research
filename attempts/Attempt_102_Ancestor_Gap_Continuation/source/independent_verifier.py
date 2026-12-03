#!/usr/bin/env python3
"""Independent assignment-level verifier for the F3 path-frontier identity."""
from itertools import product
def mod3(n): return n%3

def independent_identity_check(L):
    total=0
    for side in product((0,1,2),repeat=L):
        for d in (0,1,2):
            nodes=[0]*(L+1); nodes[L]=d
            for k in range(L-1,-1,-1): nodes[k]=mod3(nodes[k+1]+side[k])
            for c in (0,1,2):
                left=int(nodes[0]==c)
                right=0
                for mids in product((0,1,2),repeat=L-1):
                    labels=(c,)+mids+(d,)
                    diffs=tuple(mod3(labels[j-1]-labels[j]) for j in range(1,L+1))
                    right+=int(diffs==side)
                assert left==right%3,(L,side,d,c,left,right%3)
                total+=1
    return total

def independent_frontier_check(L):
    labels=[]
    for mids in product((0,1,2),repeat=L-1):
        a=(1,)+mids+(2,)
        labels.append(tuple(mod3(a[j-1]-a[j]) for j in range(1,L+1)))
    assert len(labels)==3**(L-1)==len(set(labels))
    return {"ell":L,"terms":len(labels),"degree":L+1,"pc_schedule_bound":L+2}

if __name__=="__main__":
    total=sum(independent_identity_check(L) for L in range(1,7))
    profiles=[independent_frontier_check(L) for L in range(1,9)]
    print({"independent_assignment_checks":total,"frontier_profiles":profiles})
