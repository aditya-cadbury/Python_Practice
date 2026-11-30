#!/usr/bin/python3

# Write a Python program to add 'ing' at the end of a given string (length should be at least 3).
# If the given string already ends with 'ing', add 'ly' instead. If the string length of the given string is less than 3, leave it unchanged.
# Sample String: 'abc' Expected Result: 'abcing' Sample String: 'string' Expected Result: 'stringly'

str1 = input("Enter a String : ")

def ingly(a):
    if len(a) >= 3:
        value = a[-1:-4:-1]
        value_rev = value[::-1]

        if value_rev != 'ing':
            result = a + "ing"
            print(result)
        elif value_rev == 'ing':
            # Slicing the list only till ing - removing ing
            a = a[:-3]
            result = a + 'ly'
            print(result)
        else:
            result = a
            print(result)

ingly(str1)
