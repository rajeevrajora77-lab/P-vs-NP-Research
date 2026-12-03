# Positive one-hot clause certificate over F3

For one node abbreviate its indicators by x0,x1,x2. The positive clause (x0 OR x1 OR x2) has polynomial
C=(1-x0)(1-x1)(1-x2)=1-(x0+x1+x2)+(x0*x1+x0*x2+x1*x2)-x0*x1*x2=0.
The pairwise at-most-one axioms are A01=x0*x1=0, A02=x0*x2=0, A12=x1*x2=0.
Multiply A01 by x2 in one legal single-variable PC step to derive T=x0*x1*x2=0 at degree 3.
Then the exact raw-polynomial linear combination is
-C+A01+A02+A12-T=x0+x1+x2-1.
Thus the linear one-hot equation is derivable from the positive clause and pairwise at-most-one axioms at degree 3. This is a polynomial-calculus certificate, not merely a pointwise argument.
