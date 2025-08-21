# -*- coding: utf-8 -*-
"""
Created on Sun Aug  3 08:01:35 2025

@author: India
"""

def reverseAndSlice(inputList):
    length = len(inputList)
    
    if length % 3 != 0:
        return "List cannot be evenly divided into 3 equal chunks"
    
    chunkSize = length // 3
    print(chunkSize)
    
    chunk1 = inputList[0:chunkSize][::-1]
    print(chunk1)
    chunk2 = inputList[chunkSize:2*chunkSize][::-1]
    print(chunk2)
    chunk3 = inputList[2*chunkSize:][::-1]
    print(chunk3)
    
    return [chunk1,chunk2,chunk3]

myList = [1,2,3,4,5,6,7,8,9]
result = reverseAndSlice(myList)
print("Reversed and chunked List : ",result)