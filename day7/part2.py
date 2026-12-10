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

    info = defaultdict(list)
    
    for line in everyth():
        X,*l = line.split()
        if l[1]=="at":
            x,y = map(int,l[2].split(','))
            info[X].append((0,x,y))
        elif l[1]=="between":
            Y,Z = l[2],l[4]
            info[X].append((1,Y,Z))
            info[Z].append((3,Y,X))#paganon->
            info[Y].append((3,Z,X))
        else:
            dx,dy=map(int,l[1].split(','))
            Y=l[3]
            info[X].append((2,dx,dy,Y))
            info[Y].append((2,-dx,-dy,X))

    visited = set()

    meom = {}
    def ev(X):
        if X not in info:
            return None

        if X in meom:
            return meom[X]

        if X in visited:
            return None

        visited.add(X)

        for lex in info[X]:
            typ,*v=lex
            if typ==0:
                meom[X]=v
                return v
            if typ==1:
                Y,Z=ev(v[0]),ev(v[1])
                if Y == None or Z==None:
                    continue
                x1,y1=Y
                x2,y2=Z
                meom[X]=((x1+x2)//2,(y1+y2)//2)
                return ((x1+x2)//2,(y1+y2)//2)
            elif typ==2:
                Y=ev(v[2])
                if Y==None:
                    continue
                x,y=Y
                meom[X]=(x+v[0],y+v[1])
                return (x+v[0],y+v[1])
            else:
                Y,Z=ev(v[0]),ev(v[1])
                if Y == None or Z==None:
                    continue
                x1,y1=Y
                x2,y2=Z
                dx=x2-x1
                dy=y2-y1
                meom[X]=(x2+dx,y2+dy)
                return (x2+dx,y2+dy)
        
        return None
    #DWPWBJ is -165,-119 from X (from input)
    before =0
    for i in range(len(info)):

        if before!=len(meom):
            before=len(meom)
            print(before)
            
        visited.clear()

        for X in info.keys():
            if X not in meom:
                ev(X)
    O(ev("X"))

    #._.-._.-._.-._.-  end  ._.-._.-._.-._.- #

    sys.stdout.write("\n".join(map(str,out))+"\n")

if __name__ == "__main__":
    start = time()
    solve()
    end = time()
    print(end-start)