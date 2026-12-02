import math, statistics as st
raw="""NL 28 15 43 18|SE 27 14 34 19|DK 27 16 40 15|SI 27 12 36 15|DE 24 16 32 22|LU 23 15 33 24|EE 23 16 39 13|AT 21 17 28 22|BE 20 22 30 26|MT 20 13 26 19|SK 20 17 27 20|HR 20 16 24 22|IE 19 17 31 22|IT 18 19 25 26|FR 17 18 25 25|CZ 17 16 25 21|FI 17 27 40 11|HU 16 12 22 17|LT 16 19 25 21|EL 16 19 19 29|BG 15 20 20 26|PL 15 20 20 25|CY 15 19 19 30|ES 13 22 19 27|RO 12 14 13 30|LV 11 24 20 25|PT 11 19 16 28"""
pop=dict(DE=83577100,FR=68635900,IT=58934200,ES=49078000,PL=36497500,RO=19036400,NL=18044000,BE=11900100,CZ=10909500,PT=10749600,SE=10587700,EL=10409500,HU=9539500,AT=9197200,BG=6437400,DK=5992700,FI=5636000,IE=5439900,SK=5419500,HR=3874400,LT=2890700,SI=2130900,LV=1856900,EE=1370000,CY=979900,LU=682000,MT=574300)
pisa=dict(BG=426,IT=484,ES=486,HU=492,PT=494,PL=506,AT=506,CZ=507,NL=517,DK=521)
rows=[]
for r in raw.split("|"):
    c,h,l,kh,kl=r.split(); rows.append(dict(c=c,h=int(h),l=int(l),kh=int(kh),kl=int(kl),pop=pop[c]))
def z(vals):
    m=st.mean(vals); s=st.pstdev(vals); return [(v-m)/s for v in vals]
# Need components: 100-high, overall low, knowledge low
n1=z([100-r['h'] for r in rows]); n2=z([r['l'] for r in rows]); n3=z([r['kl'] for r in rows])
need=[(a+b+c)/3 for a,b,c in zip(n1,n2,n3)]
gap=[r['pop']*(100-r['h'])/100 for r in rows]   # people not at high level (total pop proxy)
sc=z([math.log(g) for g in gap])
for r,nd,s,g in zip(rows,need,sc,gap):
    r['need']=nd; r['scale']=s; r['gap_m']=g/1e6; r['P']=0.6*nd+0.4*s
tot_pop=sum(pop.values()); tot_gap=sum(gap)
print("EU pop",tot_pop, "non-high (pop-weighted, total pop proxy) m", round(tot_gap/1e6,1), "share", round(tot_gap/tot_pop*100,1))
# correlation PISA vs FE525 high
cs=[r for r in rows if r['c'] in pisa]
x=[pisa[r['c']] for r in cs]; y=[r['h'] for r in cs]; y2=[r['kh'] for r in cs]
def corr(a,b):
    ma,mb=st.mean(a),st.mean(b); return sum((i-ma)*(j-mb) for i,j in zip(a,b))/math.sqrt(sum((i-ma)**2 for i in a)*sum((j-mb)**2 for j in b))
print("n",len(cs),"r(PISA, FE high)",round(corr(x,y),2),"r(PISA, FE know high)",round(corr(x,y2),2))
print(f"{'C':3}{'high':>5}{'low':>5}{'kLow':>5}{'need_z':>8}{'gap_m':>8}{'scale_z':>8}{'P':>7}")
for r in sorted(rows,key=lambda r:-r['P']):
    print(f"{r['c']:3}{r['h']:5}{r['l']:5}{r['kl']:5}{r['need']:8.2f}{r['gap_m']:8.1f}{r['scale']:8.2f}{r['P']:7.2f}")
# sensitivity: weights 0.8/0.2 and 0.4/0.6 top 8
for w in (0.8,0.4):
    top=sorted(rows,key=lambda r:-(w*r['need']+(1-w)*r['scale']))[:8]
    print("w_need",w,[r['c'] for r in top])
