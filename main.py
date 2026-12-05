import json,re
from pathlib import Path
M={"happy":"yay","sad":"sorry","tired":"rest","anxious":"breathe","angry":"vent","excited":"thrilling","lonely":"company","bored":"game"}
W=lambda s:re.findall(r"[^\W_]+",s)
N=lambda s:[w for w in W(s)if w!="I"and w[0].isupper()]
p=next(Path("/input").glob("*.in"))
d=json.loads(p.read_text("utf-8"))
m={w.lower()for w in W(d["message"])if len(w)>=3}
u=[h[6:]for h in d["history"]if h.startswith("user: ")]
b=[l for l in u if any(len(w)>=3 and w.lower()in m for w in W(l))]
r=[]
for l in b:
 for n in N(l):
  if n not in r:r.append(n)
q=f"hey {d['name']}, {M[d['mood']]}"
if r:q+=f", i remember {' and '.join(r)}"
q+=" and i am here."
c=[h[11:]for h in d["history"]if h.startswith("companion: ")]
if c and[w.lower()for w in W(c[-1])]==[w.lower()for w in W(q)]:q=q[:-1]+" truly."
a=N(d["message"])
Path("/output").mkdir(exist_ok=True)
Path(f"/output/{p.stem}.out").write_text(json.dumps({"reply":q,"remember":[" ".join(a)]if a else[]},ensure_ascii=False)+"\n","utf-8")
