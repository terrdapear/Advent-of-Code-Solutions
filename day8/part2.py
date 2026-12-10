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

    s = "spwrnjck"
    n=len(s)
    start=1680-1 +100000000000000
    l = 16

    def T(i):
        return i*(i+1)//2

    def MT(x):
        l,r = 0,x+1
        m = l + (r-l)//2
        while not (T(m)<=x and T(m+1)>x):
            print(m)
            if T(m)<x:
                l=m
            else:
                r=m
            m = l + (r-l)//2
        return m
    
    def S(x):
        n=len(s)
        print(x)
        if x<n:
            return s[x]
        i = MT(x-n)
        j=x-n-T(i)
        print(i,j)
        return S(2*i-j)

    O("".join([S(x) for x in range(start,start+l)]))

    #._.-._.-._.-._.-  end  ._.-._.-._.-._.- #

    sys.stdout.write("\n".join(map(str,out))+"\n")

if __name__ == "__main__":
    start = time()
    solve()
    end = time()
    print(end-start)