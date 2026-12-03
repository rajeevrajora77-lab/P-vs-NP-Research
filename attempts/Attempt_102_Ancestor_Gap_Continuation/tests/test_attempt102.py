import unittest
from itertools import product
from path_frontier import check_assignments,check_frontier_structure,check_schedule,frontier_terms
from raw_polynomial_verifier import check_step

class Attempt102Tests(unittest.TestCase):
    def test_assignment_identities(self):
        self.assertEqual(check_assignments(5)["by_path_length"],{1:27,2:81,3:243,4:729,5:2187})
    def test_frontier_counts_and_degrees(self):
        for r in check_frontier_structure(7):
            self.assertEqual(r["frontier_monomials"],3**(r["ell"]-1))
            self.assertEqual(r["frontier_degree"],r["ell"]+1)
    def test_single_variable_schedule(self):
        for r in check_schedule(6):
            self.assertEqual(r["gate_context_equations"],(3**r["ell"]-1)//2)
            self.assertEqual(r["max_degree"],r["ell"]+2)
    def test_no_frontier_collisions(self):
        for L in range(1,8):
            t=frontier_terms(L,0,2)
            self.assertEqual(len(t),len(set(t)))
    def test_raw_coefficient_identities(self):
        for L in range(1,5):
            for i in range(1,L+1):
                for c,d in product(range(3),repeat=2):
                    self.assertTrue(check_step(i,L,c,d))
if __name__=="__main__": unittest.main()
