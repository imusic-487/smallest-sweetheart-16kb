import json,os,re
W=re.compile(r'[^\W_]+')
M={'happy':'yay wonderful delighted celebrate glad sunshine','sad':'sorry hug comfort gentle tissues heart','tired':'rest nap cozy recharge cheer pillow','anxious':'breathe steady safe calm slowly grounded','angry':'vent unfair fuming rant frustrating steam','excited':'thrilling buzzing woohoo eager ecstatic hype','lonely':'company together friend beside alone visit','bored':'game puzzle adventure explore riddle quest'}
def w(s):return W.findall(s)
def n(s):return[x for x in w(s)if x!='I'and x[0].isupper()]
I=os.environ.get('MF_IN','/input');O=os.environ.get('MF_OUT','/output')
f=sorted(x for x in os.listdir(I)if x.endswith('.in'))[0]
d=json.load(open(os.path.join(I,f),encoding='utf-8'))
a,m,h,g=d['name'],d['mood'],d['history'],d['message']
u=[x[6:]for x in h if x.startswith('user: ')]
c=[x[11:]for x in h if x.startswith('companion: ')]
q={x.lower()for x in w(g)if len(x)>=3}
r=list(dict.fromkeys(y for l in u if any(len(x)>=3 and x.lower()in q for x in w(l))for y in n(l)))
t=M[m].split()[0]
s='hey %s, %s!'%(a,t)
s+=(' I remember '+', '.join(r)+'.')if r else' Tell me more.'
if len(s)>400:s='hey %s, %s '%(a,t)+' '.join(r)
if len(s)>400:s='%s, %s '%(a,t)+' '.join(r)
if c and' '.join(x.lower()for x in w(s))==' '.join(x.lower()for x in w(c[-1])):s+=' Once more.'
e=[];v=''
for x in dict.fromkeys(n(g)):
 p=('mentioned '+x)if not v else v+', '+x
 if len(p)>100:
  if v:e.append(v);v=''
  p='mentioned '+x
  if len(p)>100:p=x
 v=p
if v:e.append(v)
os.makedirs(O,exist_ok=True)
open(os.path.join(O,f[:-3]+'.out'),'w',encoding='utf-8').write(json.dumps({'reply':s,'remember':e},ensure_ascii=False)+'\n')
