# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

def calProduct(num1,num2):
    product = num1 * num2
    if product > 1000:
        return num1+num2
    else:
        return product
    
print(calProduct(20, 30))
print(calProduct(50, 50))