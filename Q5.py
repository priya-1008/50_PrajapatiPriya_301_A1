# -*- coding: utf-8 -*-
"""
Created on Sun Aug  3 07:37:18 2025

@author: India
"""

def mergeList(list1,list2):
    oddElement = list1[1::2]
    evenElement = list2[::2]
    return oddElement + evenElement

list1 = [10,20,30,40,50,60]
list2 = [70,80,90,100,110,120]

result = mergeList(list1, list2)
print("Merged List is: ",result)