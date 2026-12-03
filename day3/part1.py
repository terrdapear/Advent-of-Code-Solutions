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

    mat = everyth()
    m, n = len(mat), len(mat[0])

    c = 0
    for i in range(m):
        for j in range(n):
            if mat[i][j]=='#':
                for k in range(1,min(m-i,n-j)):
                    if (mat[i+k][j+k],mat[i+k][j],mat[i][j+k]) == ("#","#","#"):
                        c+=1

    O(c)

    #._.-._.-._.-._.-  end  ._.-._.-._.-._.- #

    sys.stdout.write("\n".join(map(str,out))+"\n")

if __name__ == "__main__":
    start = time()
    solve()
    end = time()
    print(end-start)