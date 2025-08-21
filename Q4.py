# -*- coding: utf-8 -*-
"""
Created on Sun Aug  3 07:23:32 2025

@author: India
"""

def checkFirstLastSame(numbers):
    if len(numbers) < 1:
        return false
    return numbers[0] == numbers[-1]

list1 = [10,20,30,10]
list2 = [5,6,7]

print(checkFirstLastSame(list1))
print(checkFirstLastSame(list2))