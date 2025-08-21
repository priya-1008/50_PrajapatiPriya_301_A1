# -*- coding: utf-8 -*-
"""
Created on Sun Aug  3 08:32:51 2025

@author: India
"""

def isPrime(num):
    if num <= 1:
        return False
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            return False
    return True

try:
    start = int(input("Enter the start of the range: "))
    end = int(input("Enter the end of the range: "))
    
    print(f"Prime numbers between {start} and {end} are: ")
    for number in range(start, end +1):
        if isPrime(number):
            print(number, end=' ')

except ValueError:
    print("Invalid Input")