# -*- coding: utf-8 -*-
"""
Created on Sun Aug  3 08:11:18 2025

@author: India
"""

def countElements(inputList):
    countDict = {}
    for item in inputList:
        if item in countDict:
            countDict[item] += 1
        else:
            countDict[item] = 1
    return countDict

my_list = [10, 20, 10, 30, 20, 40, 10]
result = countElements(my_list)
print("Element Count Dictionary:", result)

#2nd Mehtod
from collections import Counter

my_list = [10, 20, 10, 30, 20, 40, 10]
result = dict(Counter(my_list))
print("Element Count Dictionary:", result)