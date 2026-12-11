#!/usr/bin/python3


# Write a Python program to count the occurrences of each word in a given sentence.

def occurences(s1):
    d1 = {}
    k = d1.keys()
    for i in s1:
        if i not in d1.keys():
            d1[i] =  1
        else:
            d1[i] = d1[i] + 1
    return d1

str1 = 'aditya'
result = occurences(str1)
print(result)
