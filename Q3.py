# -*- coding: utf-8 -*-
"""
Created on Sun Aug  3 07:10:00 2025

@author: India
"""

def checkEvenStr(inputStr):
    return inputStr[::2]

inputString = "PythonProgramming"
result = checkEvenStr(inputString)
print("Characters at even index position: ",result)