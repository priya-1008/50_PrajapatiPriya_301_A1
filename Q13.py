# -*- coding: utf-8 -*-
"""
Created on Sun Aug  3 08:32:42 2025

@author: India
"""

list1 = [10,20,30,40]
reversedList = []

for i in range(len(list1) - 1, -1, -1):
    reversedList.append(list1[i])
    
print("Reversed List : ",reversedList)