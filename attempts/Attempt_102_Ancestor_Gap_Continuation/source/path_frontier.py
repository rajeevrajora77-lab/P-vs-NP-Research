#!/usr/bin/env python3
"""Canonical path-frontier schedule over F3; all PC multiplications are single-variable."""
from itertools import product
F3=range(3)

def f3(x): return x%3

def frontier_terms(ell,c,d):
    if ell<1: raise ValueError("ell must be >=1")
    out=[]
    for internal in product(F3,repeat=ell-1):
        a=(c,)+internal+(d,)
        out.append(tuple(f3(a[i-1]-a[i]) for i in range(1,ell+1)))
    return out

def gate_context_schedule(ell):
    out=[]
    for i in range(1,ell+1):
        for prefix in product(F3,repeat=i-1):
            a=(0,)+prefix
            labels=[f3(a[j-1]-a[j]) for j in range(1,i)]
            context=[f"z_v{ell}_d"]+[f"z_s{j}_{labels[j-1]}" for j in range(1,i)]
            degree=2
            steps=[]
            for var in context:
                degree+=1
                steps.append({"multiply_by":var,"result_degree_bound":degree})
            out.append({"gate_index":i,"prefix_internal_residues":list(prefix),
                        "context":context,"single_variable_steps":steps,
                        "final_degree_bound":i+2})
    return out

def check_assignments(max_ell=6):
    total=0; by={}
    for ell in range(1,max_ell+1):
        local=0
        for side in product(F3,repeat=ell):
            for d in F3:
                nodes=[None]*(ell+1); nodes[ell]=d
                for i in range(ell,0,-1): nodes[i-1]=f3(nodes[i]+side[i-1])
                for c in F3:
                    lhs=int(nodes[0]==c and nodes[ell]==d)
                    rhs=sum(int(tuple(side)==b and nodes[ell]==d) for b in frontier_terms(ell,c,d))%3
                    assert lhs==rhs,(ell,side,c,d,lhs,rhs)
                    local+=1
        by[ell]=local; total+=local
    return {"total_assignment_checks":total,"by_path_length":by}

def check_frontier_structure(max_ell=8):
    rows=[]
    for ell in range(1,max_ell+1):
        terms=frontier_terms(ell,1,2)
        assert len(terms)==3**(ell-1)==len(set(terms))
        rows.append({"ell":ell,"frontier_monomials":len(terms),
                     "frontier_degree":ell+1,"canonical_pc_degree_bound":ell+2})
    return rows

def check_schedule(max_ell=6):
    rows=[]
    for ell in range(1,max_ell+1):
        s=gate_context_schedule(ell)
        assert len(s)==(3**ell-1)//2
        assert max(x["final_degree_bound"] for x in s)==ell+2
        rows.append({"ell":ell,"gate_context_equations":len(s),
                     "single_variable_multiplications":sum(len(x["single_variable_steps"]) for x in s),
                     "max_degree":ell+2})
    return rows

if __name__=="__main__":
    import json
    print(json.dumps({"assignments":check_assignments(6),
      "frontier_structure":check_frontier_structure(8),
      "schedule":check_schedule(6)},indent=2))
