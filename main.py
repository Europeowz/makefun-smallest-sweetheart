import json,os
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'safe','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
def W(s):
 o=[];a=''
 for c in s:
  if c.isalnum():a+=c
  elif a:o.append(a);a=''
 return o+[a] if a else o
f=[x for x in os.listdir('/input') if x.endswith('.in')][0]
d=json.load(open('/input/'+f,encoding='utf-8'))
g=d['history'];m=d['message']
u=[x[6:] for x in g if x.startswith('user: ')]
p=[x[11:] for x in g if x.startswith('companion: ')]
s={w.lower() for w in W(m) if len(w)>2}
N=lambda t:[w for w in W(t) if w!='I' and w[0].isupper()]
r=[]
for l in u:
 if any(len(w)>2 and w.lower() in s for w in W(l)):
  for w in N(l):
   if w not in r:r.append(w)
t='oh '+d['name']+', '+M.get(d['mood'],'yay')
if r:t+=' '+' '.join(r)
L=lambda z:[w.lower() for w in W(z)]
if p and L(t)==L(p[-1]):t+=' again'
v=[];q=set()
for w in N(m):
 if w in q:continue
 q.add(w)
 if v and len(v[-1])+1+len(w)<101:v[-1]+=' '+w
 else:v.append(w)
os.makedirs('/output',exist_ok=True)
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':t,'remember':v[:10]})+'\n')
