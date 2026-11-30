#!/usr/bin/python3

# Write a Python program to get a single string from two given strings,
# separated by a space and swap the first two characters of each string. Sample String: 'abc', 'xyz'
# Expected Result: 'xyc abz' Sample String: 'Hello', 'World' Expected Result: 'Wollo Herld'
# Test cases: a. both empty string input b. 'a', 'abc' c. '', 'abc' d. '123', 'wow'


def swapFirstTwoChars(a,b):
    value = b[:2] + a[2:] + " " + a[:2] + b[2:]
    return value


# MAIN
str1 = input("Enter string 1 : ")
str2 = input("Enter string 2 : ")

result = swapFirstTwoChars(str1,str2)
print(result)
