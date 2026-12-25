#!/usr/bin/env python3
"""eidolon — query the Project Eidolon paper as a graph, full text included.
Graph is an index, never a replacement: every command can print the full section.
Usage:
  eidolon overview            map of the paper (sections, sizes, links)
  eidolon section 1B.36       full text of a section
  eidolon search governor     sections mentioning a term, ranked
  eidolon neighbors 1B.36     what a section links to / is linked from
  eidolon refs 1B.36         references cited by a section
  eidolon path 1A 1B.36       shortest link path between sections
"""
import re, sys, pathlib, collections, json
def _paper():
    for c in [pathlib.Path(__file__).resolve().parent/"paper.md", pathlib.Path.cwd()/"paper.md", pathlib.Path.home()/"workspace/caine-creative-ai/paper.md"]:
        if c.exists(): return c
    return pathlib.Path("paper.md")
PAPER = _paper()
def load():
    lines=PAPER.read_text(errors='ignore').splitlines()
    secs=[]; cur=None; fence=False
    for line in lines:
        if line.strip().startswith('```'): fence=not fence
        m=None if fence else re.match(r'^(#{1,4})\s+(.+)$',line)
        if m:
            if cur: secs.append(cur)
            cur={'level':len(m.group(1)),'title':m.group(2).strip(),'text':[]}
        elif cur is not None: cur['text'].append(line)
    if cur: secs.append(cur)
    bynum={}
    for i,s in enumerate(secs):
        s['id']=i; s['body']='\n'.join(s['text']).strip(); s['words']=len(s['body'].split())
        m=re.match(r'^(\d+[A-Z]?(?:\.\d+)*)\b',s['title']); s['num']=m.group(1) if m else None
        if s['num']: bynum[s['num']]=s
        s['refs']=sorted(set(int(x) for x in re.findall(r'\[(\d{1,4})\]',s['body'])))
        s['links']=sorted(set(t for t in re.findall(r'§\s*(\d+[A-Z]?(?:\.\d+)+)',s['body']) if t in bynum))
    stack=[]
    for s in secs:
        while stack and stack[-1]['level']>=s['level']: stack.pop()
        if stack and stack[-1]['num'] and s['num']:
            if stack[-1]['num'] not in s['links']: s['links'].append(stack[-1]['num'])
            if s['num'] not in stack[-1]['links']: stack[-1]['links'].append(s['num'])
        stack.append(s)
    for s in secs: s['linked_from']=sorted(x['num'] for x in secs if s['num'] and s['num'] in x['links'] and x['num'])
    return secs,bynum
def find(bynum,secs,q):
    if q in bynum: return bynum[q]
    hits=[s for s in secs if q.lower() in s['title'].lower()]
    return hits[0] if hits else None
def main():
    secs,bynum=load(); args=sys.argv[1:]
    if not args or args[0]=='overview':
        print(f"Project Eidolon paper: {sum(s['words'] for s in secs):,} words, {len(secs)} sections, refs to {max(max(s['refs']) for s in secs if s['refs'])}")
        for s in secs:
            if s['level']<=2: print(f"  {s['title']}  ({s['words']:,}w)")
        print("\nTry: eidolon section 1A | eidolon search governor | eidolon neighbors 1B.36")
    elif args[0]=='section' and len(args)>1:
        s=find(bynum,secs,args[1])
        print(f"# {s['title']}\n\n{s['body']}" if s else "not found")
    elif args[0]=='search' and len(args)>1:
        q=' '.join(args[1:]).lower()
        hits=sorted(((s['body'].lower().count(q),s) for s in secs if q in s['body'].lower()),reverse=True,key=lambda x:x[0])
        for c,s in hits[:15]: print(f"{c:4d}x  {s['title']}")
        if not hits: print("no matches")
    elif args[0]=='neighbors' and len(args)>1:
        s=find(bynum,secs,args[1])
        if not s: print("not found"); return
        print(s['title']); print(" links to:",', '.join(s['links']) or '-'); print(" linked from:",', '.join(s['linked_from']) or '-')
    elif args[0]=='refs' and len(args)>1:
        s=find(bynum,secs,args[1]); print(', '.join(f"[{r}]" for r in s['refs']) if s else "not found")
    elif args[0]=='path' and len(args)>2:
        a,b=find(bynum,secs,args[1]),find(bynum,secs,args[2])
        if not a or not b: print("not found"); return
        prev={a['num']:None}; dq=collections.deque([a['num']])
        while dq:
            n=dq.popleft()
            if n==b['num']: break
            for t in bynum[n]['links']+bynum[n]['linked_from']:
                if t not in prev: prev[t]=n; dq.append(t)
        if b['num'] not in prev: print("no path"); return
        path=[]; n=b['num']
        while n: path.append(n); n=prev[n]
        print(' -> '.join(reversed(path)))
    elif args[0]=='json':
        print(json.dumps({'sections':[{'num':s['num'],'title':s['title'],'words':s['words'],'refs':s['refs'],'links':s['links']} for s in secs]}))
    else:
        print(__doc__)
if __name__=='__main__': main()
