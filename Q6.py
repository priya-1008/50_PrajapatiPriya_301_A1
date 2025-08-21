# -*- coding: utf-8 -*-
"""
Created on Sun Aug  3 07:43:04 2025

@author: India
"""

def repositionElement(inputList):
    if len(inputList) > 4:
        element = inputList.pop(4)
        inputList.insert(1,element)
        inputList.append(element)
    return inputList

myList = [10,20,30,40,50,60,70]
result = repositionElement(myList)
print("Uodated List: ",result)