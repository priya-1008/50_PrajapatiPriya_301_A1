# -*- coding: utf-8 -*-
"""
Created on Sun Aug  3 07:04:19 2025

@author: India
"""

prev_num = 0

print("Current Number  Previous Number  Total Sum")
for current_num in range(10):
    total = current_num + prev_num
    print(f"{current_num:<16}{prev_num:<18}{total}")
    prev_num = current_num