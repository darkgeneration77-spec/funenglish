import asyncio, json, pathlib, re, itertools
import edge_tts
s=pathlib.Path('index.html').read_text()
texts=set()
for name in ('primary6','intelligence'):
 m=re.search(r'const '+name+r'\s*=\s*',s)
 if m:
  rows,_=json.JSONDecoder().raw_decode(s[m.end():])
  for r in rows:
   for k in ('w','en','col'):
    if r.get(k): texts.add(r[k])
   texts.update(r.get('parts',[])); texts.update(c[1] for c in r.get('chunks',[]))
for groups in [(['The children','The pupils'],['laughed','ran']),(['The pupils','The firefighters'],['helped','rescued'],['the child','the family']),(['The children','The pupils'],['were','seemed'],['happy','tired'])]:
 texts.update(' '.join(p)+'.' for p in itertools.product(*groups))
texts.update(['protect','reduce','recycle','save','avoid','plant','pollution','reusable','We should protect the environment.','Students should reduce plastic waste.','People can recycle used paper.','We must save water.','We should avoid single-use plastics.','Students can plant more trees.','We must reduce air pollution.','People should use reusable bags.'])
async def main():
 d=pathlib.Path('audio');d.mkdir(exist_ok=True)
 for t in sorted(texts):
  p=d/(t.strip().encode().hex()+'.mp3')
  if p.exists() and p.stat().st_size>0: continue
  for attempt in range(3):
   try:
    await edge_tts.Communicate(t,'en-GB-SoniaNeural',rate='-15%').save(str(p));break
   except Exception:
    p.unlink(missing_ok=True)
    if attempt==2: raise
    await asyncio.sleep(3)
 print(len(texts),'audio entries')
asyncio.run(main())
