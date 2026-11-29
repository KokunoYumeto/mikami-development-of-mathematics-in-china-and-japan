"""Independent second-reading checks of the iteration on scan PDF 144."""
import json
import sympy as s
import mpmath as mp
x,h=s.symbols("x h")
T=10/(x*x+1)
U=1/(x*x-3*x+3)
error=s.factor(U.subs(x,1+h)-1)
assert s.simplify(error-h*(1-h)/(1-h+h*h))==0
assert s.diff(U,x).subs(x,1)==1
assert s.diff(T,x).subs(x,2)==-s.Rational(8,5)
r=s.Rational(548,10000)
q=s.Integer(10)
for a in [58,138,170,110,30]: q=q*r+a
limited=30+r*s.Rational(119740,1000)
mp.mp.dps=50
f=lambda z: -2+30*z+110*z**2+170*z**3+138*z**4+58*z**5+10*z**6
root=mp.findroot(f,mp.mpf("0.055"))
print(json.dumps({"repelling_derivative":str(s.diff(T,x).subs(x,2)),"boundary_example":"p(x)=(x-1)^3; T(x)=1/(x²-3x+3)","boundary_derivative":1,"boundary_error":str(error),"proof":"For 0<|h|<1, 0<(1-h)/(1-h+h²)<1. Signed errors decrease in magnitude, and their only possible fixed limit is zero. Thus |Tprime(root)|<1 is sufficient, not necessary.","third_column_limited":str(limited.evalf(30)),"third_column_full":str(q.evalf(40)),"positive_root":str(root)},indent=2))
