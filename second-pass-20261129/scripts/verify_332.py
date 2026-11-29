"""Integrated skew-surface coefficients and rearrangement, scanpage332."""
import sympy as s
p,z=s.symbols('p s',positive=True)
# I_j=integral0¹(1+t*u²)^(1/2-j)du; p=1+t.
I={2:1/s.sqrt(p)}
for j in range(3,6):I[j]=s.factor((p**(s.Rational(3,2)-j)+(2*j-4)*I[j-1])/(2*j-3))
D={j:s.binomial(s.Rational(1,2),j)*z**j/(2*j+1)*I[j] for j in range(2,6)}
A=[None,z*s.sqrt(p)/2];A.append(A[1]*z/(4*p));A.append(A[2]*z/(6*p));A.append(3*A[3]*z/(8*p));A.append(5*A[4]*z/(10*p))
T={2:-A[2]/5,3:(z*A[2]/3+A[3])/7,4:-(z*z*A[2]/6+z*A[3]/2+A[4])/9,5:(z**3*A[2]/10+6*z*z*A[3]/20+6*z*A[4]/10+A[5])/11}
assert all(s.simplify(D[j]-T[j])==0 for j in range(2,6))
printed5=15*z**5/s.Integer(11*3840)*(s.Rational(1,5)*(s.Rational(1,3)*(48/s.sqrt(p)+24/p**s.Rational(3,2))+6/p**s.Rational(5,2))+1/p**s.Rational(5,2))
refined5=printed5+15*z**5/s.Integer(11*3840)*(1/p**s.Rational(7,2)-1/p**s.Rational(5,2))
assert s.simplify(D[5]-refined5)==0
assert s.simplify(D[5]-printed5)!=0
print('D2..D5 refined:',D)
print('D5 original last p²sqrt(p) needs p³sqrt(p).')
print('All A triangle terms agree; the final 1/11 column is positive.')
# Top25 entries: generalized binomial coefficient divided by2m+1.
for j in range(5):
 print('top D'+str(j),[s.binomial(s.Rational(1,2),j)*s.binomial(s.Rational(1,2)-j,m)/((2*j+1)*(2*m+1)) for m in range(5)])
