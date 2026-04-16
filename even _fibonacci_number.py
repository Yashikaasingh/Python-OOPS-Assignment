#!/bin/python3

import sys


t = int(input().strip())
for a0 in range(t):
    n = int(input().strip())
    a=1
    b=2
    total=0
    
    while a<=n:
        if a%2==0:
            total=total+a
        c= a+b
        a=b
        b=c
    print(total)
    