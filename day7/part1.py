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

    everyth = lambda : list(sys.stdin.read().splitlines())
    
    INF = 10**18
    MOD = 10**9 + 7 #998_244_353
    
    #._.-._.-._.-._.- start ._.-._.-._.-._.- #

    info = {}
    
    for line in everyth():
        X,*l = line.split()
        if l[1]=="at":
            x,y = map(int,l[2].split(','))
            info[X] = (0,x,y)
        elif l[1]=="between":
            Y,Z = l[2],l[4]
            info[X] = (1,Y,Z)
        else:
            dx,dy=map(int,l[1].split(','))
            Y=l[3]
            info[X]=(2,dx,dy,Y)

    @cache
    def ev(X):
        typ,*v=info[X]
        if typ==0:
            return v
        if typ==1:
            Y,Z=ev(v[0]),ev(v[1])
            x1,y1=Y
            x2,y2=Z
            return ((x1+x2)//2,(y1+y2)//2)
        else:
            x,y=ev(v[2])
            return (x+v[0],y+v[1])
    
    O(ev("SHOVEL"))

    #._.-._.-._.-._.-  end  ._.-._.-._.-._.- #

    sys.stdout.write("\n".join(map(str,out))+"\n")

if __name__ == "__main__":
    start = time()
    solve()
    end = time()
    print(end-start)