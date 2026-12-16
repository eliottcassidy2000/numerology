import re, bisect, json, sys
lines=open(sys.argv[1]).read().splitlines()
depth={}
math=False; env=None; active=True; inside=False; sec="Abstract"; refs={}; kinds={}
tabs={"tabular","array"}; ignore={"tikzpicture","verbatim","thebibliography"}
disp=re.compile(r'\\(begin|end)\{(align\*?|equation\*?|gather\*?|multline\*?|displaymath|eqnarray\*?)\}')
token=re.compile(r'(?:\d+\.\d+|(?<!\d)\.\d+|\d+)')
for i,raw in enumerate(lines,1):
 if raw.startswith(r'\begin{document}'): inside=True
 if not inside:continue
 if raw.startswith(r'\begin{thebibliography}') or raw.startswith(r'\bibliography'):break
 line=re.split(r'(?<!\\)%',raw)[0]
 for kind in [*ignore,*tabs]:
  if r'\begin{'+kind+'}' in line: depth[kind]=True
  if r'\end{'+kind+'}' in line: depth[kind]=False
 if any(depth.get(it) for it in ignore):continue
 m=re.match(r'\\section\{([^}]+)\}',line)
 if m:sec=m.group(1)
 for name in ['label','ref','eqref','pageref','cite','Plab','Wlab','Hlab','Pfull','Wfull','Hfull','tag']:
  line=re.sub(r'\\'+name+r'(?:\[[^]]*\])?\{[^}]*\}','',line)
 line=re.sub(r'(?<=\d)\\,(?=\d{3}(?!\d))','',line)
 # Delimiters, display environments, and non-math cells of real tables.
 chunks=re.split(r'(\\\(|\\\)|\\\[|\\\]|(?<!\\)\$|\\(?:begin|end)\{(?:align\*?|equation\*?|gather\*?|multline\*?|displaymath|eqnarray\*?)\})',line)
 for chunk in chunks:
  if chunk in [r'\(',r'\[']:math=True;continue
  if chunk in [r'\)',r'\]']:math=False;continue
  if chunk=="$":math=not math;continue
  dm=disp.fullmatch(chunk)
  if dm:env=dm.group(2) if dm.group(1)=="begin" else None;continue
  kinds[sec]=kinds.get(sec,0)
  table=any(depth.get(it) for it in tabs)
  if not (math or env or table):continue
  if table and (r'\begin{tabular}' in chunk or r'\begin{array}' in chunk):continue
  chunk=re.sub(r'\\[A-Za-z]+','',chunk)
  for tok in token.findall(chunk):
   refs.setdefault(sec,{}).setdefault(tok,[]).append(i)
   kinds[sec]+=1
print(json.dumps({"sections":refs,"counts":kinds}))
