#!/usr/bin/python3

import string

# Write a Python program to count uppercase, lowercase, special characters and numeric values in a given string.

str1 = input("Enter a String : ")

count_u = 0
count_l = 0
count_spl = 0

for i in str1:
    if i.isupper():
        count_u = count_u + 1
    if i.islower():
        count_l = count_l + 1
    if i in string.punctuation:
        count_spl = count_spl + 1
print(f"Upper count : {count_u} \nLower Count : {count_l} \nSpecial Character : {count_spl}")
