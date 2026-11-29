"""Exact second elimination certificate for PDF 269 (printed page 255)."""
import sympy as s
u,b,A,H,K,S=s.symbols("u b A H K S")
v=b**2  # u=a^2, H=h^2, K=k^2
F=(S+b)**2*(u*A**2-v*S**2)-H*S**2*(u-v)
G=K*S**2*(u-v)-(S**2-A**2)*(b*S+u)**2
P=-u*A**2-v*A**2-u*v+H*u+K*v
Q=-u-v-A**2+H+K
C=u*v*A**2
D=P**2*Q**2+4*Q**3*C+4*P**3+18*P*Q*C-27*C**2
factor=A**4*b**4*u**2*(u-b**2)**4
assert s.expand(s.resultant(F,G,S)-factor*D)==0
print("Verified: the second pair has the same elimination relation, with factor A^4 a^4 b^4 (a^2-b^2)^4.")
