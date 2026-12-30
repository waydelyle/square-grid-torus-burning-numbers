"""Independent simultaneous graph burning check. No solver or third party modules."""
import sys
from collections import deque
from pathlib import Path

def check(raw, expected=None):
    head,*body=raw.splitlines()
    mode,side,steps=head.split()
    n,k=int(side),int(steps)
    if mode not in ('T','G') or not 3<=n<=500 or not 1<=k<=n*n:
        raise ValueError('bad header')
    if expected and (mode,n,k)!=expected:
        raise ValueError('wrong instance')
    if len(body)!=k:
        raise ValueError('wrong sequence length')
    sources=[]
    for line in body:
        a,b=map(int,line.split())
        if not (0<=a<n and 0<=b<n):
            raise ValueError('invalid coordinate')
        sources.append(n*a+b)
    edges=[set() for _ in range(n*n)]
    for v,adj in enumerate(edges):
        row,col=divmod(v,n)
        for other,ok in [(v+n,row!=n-1),(row*n+(col+1)%n,col!=n-1)]:
            if ok or mode=='T':
                adj.add(other%(n*n))
                edges[other%(n*n)].add(v)
    if sum(map(len,edges))!=4*n*(n if mode=='T' else n-1):
        raise ValueError('edge count')
    # Shortest paths in the actual undirected graph for every ignition.
    mult=[0]*len(edges)
    for t,s in enumerate(sources,1):
        q=deque([s])
        dist={s:0}
        while q:
            u=q.popleft()
            for v in edges[u]:
                if v not in dist:
                    dist[v]=dist[u]+1
                    q.append(v)
        for j,z in enumerate(sources[t:],t+1):
            if dist[z]<j-t:
                raise ValueError(f'source {j} burned before ignition by {t}')
        for v,d in dist.items():
            mult[v]+=int(d<=k-t)
    # Independent round evolution, only old fires spread.
    lit=set()
    for s in sources:
        if s in lit:
            raise ValueError('source already lit')
        lit=lit.union({s},*(edges[u] for u in lit))
    if lit!={v for v,c in enumerate(mult) if c}:
        raise ValueError('BFS and simulation disagree')
    if len(lit)!=n*n:
        v=next(v for v,c in enumerate(mult) if not c)
        raise ValueError(f'missing {n*n-len(lit)} first={divmod(v,n)}')
    cap=lambda h: (2*h**3+h)//3
    lb=1
    while cap(lb)<n*n:
        lb+=1
    return f'{mode}{n} k={k} BFS={len(lit)}/{n*n} rounds=OK pairs={k*(k-1)//2} single={mult.count(1)} volume_lb={lb}'

if __name__=='__main__':
    fail=False
    for name in sys.argv[1:]:
        try:
            print('PASS',check(Path(name).read_text()))
        except (ValueError,OSError) as e:
            print('REJECT',name,e)
            fail=True
    sys.exit(int(fail or len(sys.argv)==1))
