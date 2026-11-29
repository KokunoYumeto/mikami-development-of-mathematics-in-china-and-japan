"""Exact symbolic certificate for PDF 268 (printed page 254). Requires SymPy."""
import sympy as s
u, v, A, H, K, B = s.symbols("u v A H K B")
# u=a^2, v=b^2, H=h^2, K=k^2.
F = (u*B + v*A)**2*(v-B**2) - K*B**2*(u-v)*v
G = (A+B)**2*(u*B**2-v**2) - H*(u-v)*B**2
P = -u*A**2-v*A**2-u*v+H*u+K*v
Q = -u-v-A**2+H+K
C = u*v*A**2
D = P**2*Q**2+4*Q**3*C+4*P**3+18*P*Q*C-27*C**2
resultant = s.resultant(F, G, B)
factor = A**4*u**2*v**6*(u-v)**4
assert s.expand(resultant-factor*D) == 0
print("Verified: resultant(F,G;B) = A^4 a^4 b^12 (a^2-b^2)^4 times the printed elimination relation.")
