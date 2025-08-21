# -*- coding: utf-8 -*-
"""
Created on Sun Aug  3 08:24:28 2025

@author: India
"""

def sumNumber(n):
    total = 0
    for i in range(1,n+1):
        total += i
    return total

number = 10
print("Sum from 1 to", number, " is: ",sumNumber(number))