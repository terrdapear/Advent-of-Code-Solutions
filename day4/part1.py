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

    inp = everyth()

    total = 0

    for s in inp:
        n = len(s)
        for k in range(1,n+1):
            window = [x for x in s[:k]]
            
            goods = True
            for i in range((n+k-1)//k):
                start = k*i
                end = k*(i+1) #excl

                for j in range(start,min(n,end)):
                    a,b = s[j],window[j-start]
                    if a=="?" or a==b:
                        continue
                    elif a =='?':
                        continue
                    elif b=='?':
                        window[j-start] = a
                    else:
                        goods=False
                        break
                
                if not goods:
                    break
            
            if goods:
                total+=k
                break
    
    O(total)    

    #._.-._.-._.-._.-  end  ._.-._.-._.-._.- #

    sys.stdout.write("\n".join(map(str,out))+"\n")

if __name__ == "__main__":
    start = time()
    solve()
    end = time()
    print(end-start)