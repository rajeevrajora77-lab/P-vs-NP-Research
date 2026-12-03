#!/usr/bin/env python3
"""Coefficient-wise raw polynomial verification of P_(i-1)-P_i=sum M*G."""
from itertools import product
def add(p,q,scale=1):
    out=dict(p)
    for m,c in q.items():
        out[m]=(out.get(m,0)+scale*c)%3
        if out[m]==0: del out[m]
    return out
def mul_var(p,var):
    out={}
    for m,c in p.items():
        mm=tuple(sorted(m+(var,))); out[mm]=(out.get(mm,0)+c)%3
        if out[mm]==0: del out[mm]
    return out
def mul_monomial(p,vs):
    for v in vs: p=mul_var(p,v)
    return p
def mon(v): return {(v,):1}
def node(v,a): return f"z_{v}_{a}"
def side(i,b): return f"z_s{i}_{b}"
def P(i,L,c,d):
    out={}
    for pref in product(range(3),repeat=i):
        labels=(c,)+pref; ai=pref[-1] if i else c
        ctx=[node(f"v{L}",d)]+[side(j,(labels[j-1]-labels[j])%3) for j in range(1,i+1)]
        out=add(out,mul_monomial(mon(node(f"v{i}",ai)),ctx))
    return out
def gate(i,c):
    out=mon(node(f"v{i-1}",c))
    for b in range(3):
        out=add(out,mul_var(mon(node(f"v{i}",b)),side(i,(c-b)%3)),-1)
    return out
def check_step(i,L,c,d):
    lhs=add(P(i-1,L,c,d),P(i,L,c,d),-1); rhs={}
    for pref in product(range(3),repeat=i-1):
        labels=(c,)+pref; ctx=[node(f"v{L}",d)]+[side(j,(labels[j-1]-labels[j])%3) for j in range(1,i)]
        rhs=add(rhs,mul_monomial(gate(i,labels[-1]),ctx))
    return lhs==rhs
if __name__=="__main__":
    n=0
    for L in range(1,5):
        for i in range(1,L+1):
            for c,d in product(range(3),repeat=2):
                assert check_step(i,L,c,d),(L,i,c,d); n+=1
    print({"coefficientwise_raw_telescoping_checks":n})
