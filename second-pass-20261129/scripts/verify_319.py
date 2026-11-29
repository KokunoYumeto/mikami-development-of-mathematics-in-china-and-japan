"""Recompute the two explicit rules on scanpage319."""
import sympy as s
# Problem6: d>=2k, z=(d e^it+k e^2it)/2.
d,k,w=s.symbols('d k w',positive=True)
# Substitute w=sqrt(d²+4k²+4dk u) into the surface integral.
primitive=(w**5/s.Integer(5)+(d*d-4*k*k)*w**3/3)/(4*d*d*k)
area=s.pi/2*s.expand(primitive.subs(w,d+2*k)-primitive.subs(w,d-2*k))
printed=(40-(5-(2*k/d)**2)**2)*d*d*s.pi/15
assert s.simplify(area-printed)==0
print('surface rule:',s.factor(area))
# Problem30: similar caps with bases in one plane; let center height=r*w,
# distance from the wedge edge=r/h, and fixed sphere radiusR.
R,r,h=s.symbols('R r h',positive=True)
q=(d+k)/(d-k)
# Tangency yields y²=(r+R)²-q²(r-R)², q²=1/h²+w².
# Semiaxes in r and y:2Rq/(q²-1),2Rq/sqrt(q²-1).
major2=s.factor((4*R*q/(q*q-1))**2*(q*q-w*w))
minor2=s.factor((4*R*q)**2/(q*q-1))
sag=s.symbols('s',positive=True)
major2=s.factor(major2.subs({R:d/2,w:2*sag/d-1}))
minor2=s.factor(minor2.subs(R,d/2))
printed_major=(d+k)**2*((s.Rational(1,2)*(d/k+1))**2-((sag/d-s.Rational(1,2))*(d/k-1))**2)
printed_minor=(d+k)**2*d/k
assert s.simplify(major2-printed_major)==0
assert s.simplify(minor2-printed_minor)==0
print('cap base-center ellipse, squared diameters:',major2,minor2)
print('common-base-plane interpretation verified; the prose does not supply a diagram.')
