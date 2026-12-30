"""Independent cover relaxation. Fix only the first source by translation.
No reflections, coordinate exchange, distance formula, or solver dependencies."""
def audit(n,k):
    size=n*n
    neighbors=[[] for _ in range(size)]
    for u in range(size):
        i,j=divmod(u,n)
        for v in [i*n+(j-1)%n,((i-1)%n)*n+j]:
            neighbors[v].append(u)
            neighbors[u].append(v)
    balls=[[] for r in range(k)]
    for u in range(size):
        seen={u}
        fringe=[u]
        mask=1<<u
        for row in balls:
            row.append(mask)
            frontier=[]
            for v in fringe:
                for w in neighbors[v]:
                    if w not in seen:
                        seen.add(w)
                        mask|=1<<w
                        frontier.append(w)
            fringe=frontier
    pop=getattr(int,'bit_count',lambda m:bin(m).count('1'))
    caps=[pop(row[0]) for row in balls]
    spare=sum(caps)-size
    counts=[0]*k
    if spare==0:
        # Perfect tiling required. Keep a bitset of compatible centers for
        # each smaller radius. Closed balls meet iff d <= sum of radii.
        from functools import lru_cache
        @lru_cache(None)
        def allowed(u,d):
            reached={u}
            fringe={u}
            for _ in range(d):
                fringe={v for w in fringe for v in neighbors[w]}-reached
                reached.update(fringe)
            return ((1<<size)-1)^sum(1<<v for v in reached)
        def tile(r,options):
            counts[r]+=1
            choices=options[r]
            if r==0:return bool(choices)
            while choices:
                bit=choices&-choices
                choices-=bit
                u=bit.bit_length()-1
                opts=[options[i]&allowed(u,r+i) for i in range(r)]
                if all(opts) and tile(r-1,opts):return True
            return False
        found=tile(k-1,[(1<<size)-1]*(k-1)+[1])
    else:
        def visit(r,occupied,budget):
            counts[r]+=1
            if r==0:return True
            for mask in balls[r]:
                loss=pop(occupied&mask)
                if loss<=budget and visit(r-1,occupied|mask,budget-loss):
                    return True
            return False
        found=visit(k-2,balls[-1][0],spare)
    if found:raise RuntimeError((n,k,'cover exists'))
    print(f'PASS T{n} excludes k={k} slack={spare} nodes={sum(counts)}',flush=True)
if __name__=='__main__':
    for n,k in [(9,5),(12,6),(15,7),(22,9),(18,8),(34,12)]:audit(n,k)
