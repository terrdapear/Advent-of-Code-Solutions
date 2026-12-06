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

    n = len(g)
    best = (0,1)
    for x in g.keys():  

        if len(g[x])!=4:
            continue

        dist = {key:INF for key in g.keys()}
        dist[x]=0
        q = deque([x])
        
        while q:
            u=q.popleft()
            # print(x,u)

            if len(g[u])==3:
                best=max(best,(dist[u],x))
                break

            for v in g[u]:
                if dist[v]==INF:
                    dist[v] = dist[u]+1
                    q.append(v)

    O(best[1])

    #._.-._.-._.-._.-  end  ._.-._.-._.-._.- #

    sys.stdout.write("\n".join(map(str,out))+"\n")

if __name__ == "__main__":
    start = time()
    solve()
    end = time()
    print(end-start)