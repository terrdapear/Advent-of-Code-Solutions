from math import gcd, lcm, isqrt, log, e
from bisect import bisect_left, bisect_right, insort
from collections import defaultdict, Counter, deque
from itertools import permutations, combinations, islice
from heapq import heappush, heappop, heapify
from functools import cache, lru_cache

import sys
import os
from time import time

#sys.setrecursionlimit(250_000) # uncomment for recursion

if os.path.exists("hatdog.txt"):
    sys.stdin = open("hatdog.txt","r")

def solve():
    out = []
    
    I = sys.stdin.readline
    O = out.append

    everyth = lambda : list(sys.stdin.read().split())
    
    INF = 10**18
    MOD = 10**9 + 7 #998_244_353
    
    #._.-._.-._.-._.- start ._.-._.-._.-._.- #

    g = defaultdict(list)

    for line in everyth():
        u, v = line.split("-")
        vs = list(map(int,v.split(',')))
        g[int(u)].extend(vs)
        for V in vs:
            g[V].append(int(u))

    def coord(pts): #pts=[(x,y,d)]
        ans =[]
        for x in range(100):
            for y in range(100):
                if all([d==abs(x-x1)+abs(y-y1) for x1,y1,d in pts]):
                    ans.append((x,y))
        return ans


    pt = {
        1:(47,30),
        2:(29,59),
        3:(56,35)
    }    

    n = len(g)
    Q = deque(g[1])

    while Q:
        x=Q.popleft()
        if len(pt)==500:
            x=2026
        dist = {key:INF for key in g.keys()}
        dist[x]=0
        q = deque([x])

        while q:
            u=q.popleft()
            # print(x,u)

            for v in g[u]:
                if dist[v]==INF:
                    dist[v] = dist[u]+1
                    q.append(v)

        coords=coord([(v[0],v[1],dist[k]) for k,v in pt.items()])
        if len(coords)==1 and x not in pt:
            pt[x]=coords[0]
            for v in g[x]:
                if v not in pt:
                    Q.append(v)
        print(len(pt),x)
        print(coords)
        if x==2026:
            break
        

    #._.-._.-._.-._.-  end  ._.-._.-._.-._.- #

    sys.stdout.write("\n".join(map(str,out))+"\n")

if __name__ == "__main__":
    start = time()
    solve()
    end = time()
    print(end-start)