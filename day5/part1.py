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

    def app(n,inp):
        return n*10+inp[0]

    def mul(n,inp):
        return n*inp[0]

    def div(n,inp):
        return n//inp[0]

    def hom(n,inp):
        A,B = inp
        a = str(A)
        b = str(B)
        return int("".join([b if x==a else x for x in str(n)]))

    def oc(n,inp):
        a = []
        while n>0:
            a.append(n%8)
            n//=8
        return sum([x*(10**i) for i,x in enumerate(a)])

    def bksp(n,inp):
        return n//10

    l = everyth()
    ch = []
    for i, s in enumerate(l):
        s = s[1:len(s)-1]
        
        if s[0]=='*':
            ch.append(("MUL",int(s[1:])))
        elif s[0]=='/':
            ch.append(("DIV",int(s[1:])))
        elif s=="oct":
            ch.append(("OC",None))
        elif s=="bksp":
            ch.append(("BKSP",None))
        elif "->" in s:
            A,B = s.split("->")
            ch.append(("HOM",int(A),int(B)))
        else:
            ch.append(("APP",int(s)))

    print(ch)

    meping = {
        "MUL":mul,
        "APP":app,
        "DIV":div,
        "OC":oc,
        "BKSP":bksp,
        "HOM":hom
    }

    n = len(ch)
    uniq = set()

    for pres in range(1,4):
        for i in range(n**pres):
            comb = []
            for j in range(pres):
                comb.append(i%n)
                i//=n
            
            k = 0
            for j in comb:
                code,*inp = ch[j]
                k = meping[code](k,inp)
            uniq.add(k)

    print(sorted(uniq))
    O(sum(uniq))

    #._.-._.-._.-._.-  end  ._.-._.-._.-._.- #

    sys.stdout.write("\n".join(map(str,out))+"\n")

if __name__ == "__main__":
    start = time()
    solve()
    end = time()
    print(end-start)