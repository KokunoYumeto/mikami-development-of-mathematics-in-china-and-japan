"""Exact arithmetic checks actually performed in the sequential collation."""
import math, json

def page016():
    examples={1:(1,1),2:(2,2),10:(10,10),11:(1,11),12:(2,12),13:(3,1),20:(10,8),21:(1,9),24:(4,12),25:(5,1),26:(6,2),50:(10,2),51:(1,3),59:(9,11),60:(10,12)}
    checked={n:((n-1)%10+1,(n-1)%12+1)==ij for n,ij in examples.items()}
    stems=['chia','i','ping','hsü','chi','kong','hsin','jen','kuei']
    branches=['tsŭ','ch’ou','yin','mao','ch’ên','szŭ','wu','wei','shen','yu','wu','hai']
    assert all(checked.values()) and math.lcm(10,12)==60
    return {'examples':checked,'period':math.lcm(10,12),'printed_stem_count':len(stems),'printed_branch_count':len(branches)}

def page017():
    a=[[4,9,2],[3,5,7],[8,1,6]]
    sums=[sum(r) for r in a]+[sum(a[i][j] for i in range(3)) for j in range(3)]+[sum(a[i][i] for i in range(3)),sum(a[i][2-i] for i in range(3))]
    assert sums==[15]*8 and sorted(x for r in a for x in r)==list(range(1,10))
    return {'row_column_diagonal_sums':sums,'entries':'1 through 9 exactly once'}

def page019():
    assert 9*9==81 and 3**2+4**2==5**2==25
    return {'nine_times_nine':81,'three_squared_plus_four_squared':25,'five_squared':25}

def page022():
    from fractions import Fraction as F
    separation=135000-16000
    summer_diameter=2*separation
    summer_circumference=3*summer_diameter
    winter_diameter=2*summer_diameter
    winter_circumference=3*winter_diameter
    assert (separation,summer_diameter,summer_circumference,winter_diameter,winter_circumference)==(119000,238000,714000,476000,1428000)
    assert F('121.75')*3==365+F(1,4)
    divisor=182+F(5,8)
    q=F(119000)/divisor
    assert divisor*8==1461 and 119000*8==952000 and q==F(952000,1461)
    return {'separation':separation,'summer_diameter':summer_diameter,'summer_circumference_at_pi_3':summer_circumference,'winter_diameter':winter_diameter,'winter_circumference_at_pi_3':winter_circumference,'121.75_times_3':str(F('121.75')*3),'division':str(q),'scaled_dividend':952000,'scaled_divisor':1461}

def page025():
    from fractions import Fraction as F
    assert math.gcd(49,91)==7 and F(49,91)==F(7,13)
    printed_product=F(1,2)*F(1,2)
    proposed_product=F(1,2)*F(1,3)
    assert printed_product!=proposed_product
    # Unit-radius semicircle is a counterexample to an exact segment-area rule.
    segment_rule=F(1,2)*(2*1+1**2)
    return {'gcd_49_91':7,'reduced_fraction':str(F(49,91)),
            'mixed_number_counterexample_printed':str(printed_product),
            'mixed_number_counterexample_proposed':str(proposed_product),
            'unit_semicircle_rule':str(segment_rule),'unit_semicircle_exact':'pi/2'}

def page026():
    from fractions import Fraction as F
    length=F(240)/(1+F(1,2)+F(1,3))
    assert length==130+F(10,11) and 6+3+2==11 and 240*6==1440
    assert F(1328,240)==F(83,15)
    return {'string_weights':str(F(1328,240)),'unit_fraction_sum_1_through_11':str(sum(F(1,n) for n in range(1,12))), 'field_breadth':str(1+F(1,2)+F(1,3)),'field_length':str(length),'scaled_dividend':1440,'scaled_divisor':11}

def page029():
    from fractions import Fraction as F
    tapered_end_solid=F(10+6+8,6)*3*7
    wedge=F(2*40+20,6)*30*10
    assert tapered_end_solid==84 and wedge==5000
    # Independent Simpson evaluation: cross-sectional area is quadratic.
    assert F(7,6)*(24+4*12+0)==tapered_end_solid
    assert F(10,6)*(40*30+4*30*15+20*0)==wedge
    return {'tapered_end_solid':str(tapered_end_solid),'wedge':str(wedge),'checked_by':'exact integration via Simpson for quadratic section areas'}

def page030():
    from fractions import Fraction as F
    assert F(100*100,100-60)==250
    assert F(30*250,100-30)==107+F(1,7)
    cases=[]
    for a,b,ap,bp in [(8,3,7,4),(9,11,6,16)]:
        people=F(b+bp,a-ap);price=F(a*bp+ap*b,a-ap)
        assert a*people-b==ap*people+bp==price
        cases.append({'persons':str(people),'price':str(price),'printed_price_expression':str(F(2*a*bp,a-ap)), 'stage3_printed_numerator':a*b+ap*b,'correct_numerator':a*bp+ap*b})
    return {'runner_distance':250,'dog_further_distance':str(F(750,7)),'purchase_cases':cases}

def page032():
    from fractions import Fraction as F
    deficit=F(3)+F(3,2)-(1+2)
    surplus=(1+2+4)-(3+F(3,2)+F(3,4))
    fraction_day=deficit/(deficit+surplus)
    height=F(9,2)+F(3,4)*fraction_day
    assert deficit==F(3,2) and surplus==F(7,4) and fraction_day==F(6,13)
    assert height==4+(8+F(6,13))/10==3+4*fraction_day
    solution=[F(37,4),F(17,4),F(11,4)]
    coefficients=[[3,2,1],[2,3,1],[1,2,3]]
    assert [sum(c*x for c,x in zip(row,solution)) for row in coefficients]==[39,34,26]
    return {'deficiency':str(deficit),'surplus':str(surplus),'days':str(2+fraction_day),'height_feet':str(height),'corn_solution':[str(x) for x in solution]}

def page035():
    prices=[1200,500,300]
    rows=[[-5,6,8],[3,-9,3],[2,5,-13]]
    totals=[sum(c*x for c,x in zip(r,prices)) for r in rows]
    assert totals==[-600,0,1000]
    return {'cows_sheep_hogs':prices,'column_totals_left_to_right':totals}

def page036():
    from fractions import Fraction as F
    assert 20**2+(7*3)**2==29**2
    depth=F(5**2-1,2);reed=depth+1
    assert depth==12 and reed==13 and depth**2+5**2==reed**2
    string=F(1,2)*(F(8**2,3)+3)
    assert string==F(73,6) and string**2-(string-3)**2==8**2
    pole=F(1,2)*(10**2+1)
    assert pole==F(101,2) and pole!=55 and pole**2-(pole-1)**2==10**2
    a=F(1,10);b=F(1);diameter=a+(b/2)**2/a
    assert diameter==F(13,5) and diameter*a==a*a+(b/2)**2
    return {'vine_length':29,'pond_depth':str(depth),'reed_length':str(reed),'string_length':str(string),'pole_length':str(pole),'printed_pole_length':55,'wood_diameter':str(diameter)}

def page037():
    from fractions import Fraction as F
    breadth,height=F(14,5),F(48,5)
    assert height-breadth==F(34,5) and breadth**2+height**2==100
    assert F(1,2)*(100-2*(F(34,5)/2)**2)==F(31,5)**2
    assert 6**2+8**2==10**2 and 10-6==4 and 10-8==2
    broken_height=F(10,2)-F(3**2,2*10)
    assert broken_height==F(91,20) and broken_height**2+9==(10-broken_height)**2
    return {'first_door_breadth':str(breadth),'first_door_height':str(height),'second_door_dimensions':[6,8,10],'bamboo_break_height':str(broken_height)}

def page038():
    from fractions import Fraction as F
    a=F(7**2+3**2,2);b=7**2-a;c=3*7
    oblique=10*a/b;east=F(10*c)/b
    assert oblique==F(29,2) and east==F(21,2)
    assert oblique**2==10**2+east**2 and (10+oblique)/east==F(7,3)
    assert 250**2+(20+14)*250-2*20*1775==0
    assert F(250,2)/20==(1775-F(250,2))/(250+14)
    return {'rates':[str(a),str(b),str(c)],'oblique_walk':str(oblique),'east_walk':str(east),'square_village_distance':str(F(100*100,15)), 'rectangular_town_distance':str(F(7*9,4*15)),'square_town_side':250}

def page040():
    from fractions import Fraction as F
    assert 29*63==1827 and 6*10**7==60000000
    return {'stanza_ideographs':1827,'wheel_revolutions_at_1800_feet_per_mile':str(F(900*300*6,11)), 'yin_in_hu':10**8,'shih_weight_in_grains':10*10*24*16*30*4,'hu_capacity_in_grains':60000000,'i':10000*10000}

def page062():
    from fractions import Fraction as F
    from decimal import Decimal, localcontext
    with localcontext() as context:
        context.prec=50
        root075=Decimal('0.75').sqrt()
        ap12=(Decimal(10)**12-Decimal(267949193445)/4).sqrt()
        ap24=(Decimal(10)**12-Decimal(68148349446)/4).sqrt()
    q12=F(500000)**2+F(1339746,10)**2
    q24=F(267949193445,4)+F(340742,10)**2
    assert q12==F(6698729836129,25)
    assert q24==F(6814834946689,100)
    return {'sqrt_075':str(root075),'first_complement_correct':'0.1339746','first_complement_printed':'0.1339946','dodecagon_squared_side_micro_units':str(q12),'dodecagon_truncated':q12.numerator//q12.denominator,'apothem12':str(ap12),'next_squared_side_using_printed_inputs':str(q24),'next_integer_part':q24.numerator//q24.denominator,'next_integer_part_printed':68148349446,'apothem24':str(ap24),'last_complement_correct':str(F(1000000)-F(9914448,10)),'last_complement_printed':str(F(8595)+F(1,5))}

def page063():
    from fractions import Fraction as F
    from decimal import Decimal, localcontext
    q48=F(68148349466,4)+F(85552,10)**2
    q96=F(17110278813,4)+F(21411,10)**2
    p96=130806*1000000*24
    p192=65438*1000000*48
    a96=F(p96,10**10);a192=F(p192,10**10)
    assert a96==313+F(584,625) and a192==314+F(64,625)
    assert 2*(a192-a96)==F(210,625)
    with localcontext() as context:
        context.prec=50
        roots=[str(Decimal(v).sqrt()) for v in [17110278813,4282154012]]
        apothem=str((Decimal(10)**12-Decimal(17110278813)/4).sqrt())
    return {'squared_side48_from_consistent_previous_inputs':str(q48),'squared_side96':str(q96),'roots':roots,'apothem48':apothem,'products':[p96,p192],'required_conversion_divisor':10**10,'area96':str(a96),'area192':str(a192),'twice_difference':str(2*(a192-a96)),'upper_area':str(2*a192-a96),'pi_approximation':str(F(157,50))}

def page064():
    from fractions import Fraction as F
    def atan_interval(q,n):
        value=sum((F((-1)**k,(2*k+1)*q**(2*k+1)) for k in range(n)),F(0))
        other=value+F((-1)**n,(2*n+1)*q**(2*n+1))
        return min(value,other),max(value,other)
    a,b=atan_interval(5,20);c,d=atan_interval(239,6)
    low,high=16*a-4*d,16*b-4*c
    assert F(31415926,10**7)<low<high<F(31415927,10**7)
    assert F(355,113)>high and F(22,7)>high
    return {'pi_interval_midpoint':float((low+high)/2),'pi_interval_width':float(high-low),'printed_bounds_certified':True,'355_over_113':float(F(355,113)),'355_over_113_error_interval':[float(F(355,113)-high),float(F(355,113)-low)],'22_over_7':float(F(22,7)),'method':'Machin identity with exact rational alternating-series remainder bounds'}

def page068():
    from fractions import Fraction as F
    a,b,c=F(287,20),F(246,5),F(205,4)
    P=F(35301,50); S=F(603,20)
    assert a*b==P and a*a+b*b==c*c
    required=c-a
    assert a**3+required*a*a/2-P*P/(2*required)==0
    x=F(462,5); P2=F(26741,20)
    def residual(D):
        return x**3+F(5,2)*D*x*x+2*D*D*x+D**3/2-P2*P2/(2*D)
    assert residual(F(11,10))==0
    assert F(143,10)**2+x*x==F(187,2)**2
    assert F(143,10)*F(187,2)==P2
    return {'first_triangle_sides':list(map(str,[a,b,c])), 'first_product':str(P),'first_printed_surplus':str(S),'first_required_surplus':str(required),'first_printed_cubic_residual':str(a**3+S*a*a/2-P*P/(2*S)),'second_required_difference':'11/10','second_printed_difference':'1/10','second_residual_at_printed_difference':str(residual(F(1,10))),'second_consistent_sides':['143/10','462/5','187/2']}

def page082():
    from math import gcd
    count=0
    for m in range(2,150):
        for R in range(1,m):
            if gcd(R,m)!=1:
                continue
            a,b,u,v=1,0,R,m
            while u!=1:
                q=v//u;v-=q*u;b+=q*a
                assert a*v+b*u==m and (u-a*R)%m==0 and (v+b*R)%m==0
                q=(u-1)//v;u-=q*v;a+=q*b
                assert a*v+b*u==m and (u-a*R)%m==0 and (v+b*R)%m==0
            assert a*R%m==1
            count+=1
    return {'coprime_cases':count,'modulus_range':'2 <= m < 150','invariants':['a*v+b*u=m','u=a*R (mod m)','v=-b*R (mod m)'],'initial_cells':'left (a,b)=(1,0), right (u,v)=(R,m)','terminal_inverse':'a in upper-left when u=1','printed_wrong_cell':'left under'}

def page083():
    from fractions import Fraction as F
    from math import lcm
    Y,L=F(1461,4),F(27759,940)
    T=lcm(Y.numerator,L.numerator,60)
    assert [T/Y,T/L,F(T,60)]==[1520,18800,9253]
    modulus=lcm(83,110,135)
    solutions=[n for n in range(32,modulus,83) if n%110==70 and n%135==30]
    assert solutions==[24600]
    counts=[(24600-r)//m for m,r in [(83,32),(110,70),(135,30)]]
    assert counts==[296,223,182]
    m,s,b,d,w=F(21,20),F(12,5),F(4,5),F(8,5),F(6,5)
    h=d/2
    A=(b*s+b*b+s*s)*h*11; Ap=F(42)
    B=h*m+(h+w-d)*(s-m); C=h*s
    D=B*B+C*C+B*C; Dp=h*h*42
    Vlo=A/Ap; Vup=D/Dp
    printed_depth=(h*h*A+D)/(m*m*Dp)
    t=B/h
    corrected_upper=F(11,42)*(w-h)*(s*s+s*t+t*t)
    corrected_depth=(Vlo+corrected_upper)/(F(11,14)*m*m)
    assert corrected_upper==11*(w-h)*D/Dp
    return {'concurrence_days':T,'years':str(T/Y),'months':str(T/L),'cycles':str(F(T,60)),'rice_scaled_share':24600,'rice_scaled_period':modulus,'rice_total':738,'rice_local_measure_counts':counts,'keg':{k:str(v) for k,v in {'A':A,'A_prime':Ap,'B':B,'C':C,'D':D,'D_prime':Dp,'lower_volume':Vlo,'printed_upper_volume':Vup,'printed_cylinder_depth':printed_depth,'water_surface_diameter':t,'corrected_upper_volume':corrected_upper,'corrected_cylinder_depth':corrected_depth}.items()}}

def page086():
    from fractions import Fraction as F
    x,a,b=9,3,9
    bad=x**10+7*a*x**8+8*a*a*x**6-4*(b*b-a*a)*x*x-16*b*b*a*a*x*x-16*b*b*a*a*b
    assert bad==4427956206
    assert x**3+a*x*x-4*a*b*b==0
    assert sum(range(1,18))==153 and sum(range(9,18))==117
    balance=F(500000);monthly=F(13,2000);payments=[]
    for month in range(1,7):
        due=balance*(1+monthly);payment=min(due,F(100000));balance=due-payment
        payments.append({'month':month,'due':str(due),'payment':str(payment),'balance':str(balance)})
    assert balance==0 and F(payments[4]['balance'])>0
    return {'printed_tenth_degree_residual_at_9':bad,'correct_geometric_cubic':'x^3+a*x^2-4*a*b^2=0','diameter':9,'circumference_with_pi_3':27,'original_timbers':153,'remaining_timbers':117,'payments_interest_before_month_end_payment':payments}

if __name__=='__main__':
    result={name:fun() for name,fun in sorted(globals().copy().items()) if name.startswith('page') and callable(fun)}
    print(json.dumps(result,ensure_ascii=False,indent=2))
