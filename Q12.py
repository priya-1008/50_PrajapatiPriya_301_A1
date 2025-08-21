# -*- coding: utf-8 -*-
"""
Created on Sun Aug  3 08:29:21 2025

@author: India
"""

def divisibleBy5(inputList):
    for num in inputList:
        if num > 150:
            break
        if num % 5 == 0:
            print(num)

numbers = [10, 25, 33, 75, 120, 160, 180, 200]
divisibleBy5(numbers)