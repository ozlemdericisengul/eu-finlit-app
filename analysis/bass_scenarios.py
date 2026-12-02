import math
# wave1 ES+PT non-high (total pop proxy)
gap_w1=(49078000*0.87+10749600*0.89)
gap_w2=gap_w1+36497500*.85+58934200*.82+19036400*.88+10409500*.84
alpha=0.80
print("wave1 non-high total-pop", round(gap_w1/1e6,2), "adult(alpha .8)", round(gap_w1*alpha/1e6,2))
print("wave1+2 non-high", round(gap_w2/1e6,2), "adult", round(gap_w2*alpha/1e6,2))
def N(t,m,p,q):
    e=math.exp(-(p+q)*t); return m*(1-e)/(1+(q/p)*e)
sc={"Düşük":(0.0025,0.002,0.03),"Baz":(0.01,0.004,0.05),"Yüksek":(0.02,0.008,0.08)}
for name,(sh,p,q) in sc.items():
    for base,lab in ((gap_w1*alpha,"W1"),(gap_w2*alpha,"W1+2")):
        m=base*sh
        vals=[N(t,m,p,q) for t in (6,12,24,36)]
        tpeak=math.log(q/p)/(p+q)
        print(name,lab,"m=",round(m),"N6,12,24,36=",[round(v) for v in vals],"peak month",round(tpeak,1))
# power
z=1.959964+0.841621
for d in (0.2,0.1): print("d",d,"n/arm",round(2*z*z/d/d,1))
