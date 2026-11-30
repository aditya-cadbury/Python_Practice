#!/usr/bin/python3

# Write a Python function that takes a list of words and returns the longest word and the length of the longest one.
# Sample Output: Longest word: Exercises Length of the longest word: 9

def longest_word(a):
    max = len(a[0])

    for i in range(1,len(a)):
        if max < len(a[i]):
            max = len(a[i])
            value = a[i]
        else:
            continue
    return value,max

# MAIN
l1_in = input("Enter a list of strings comma seperated (,) : ")
l1 = l1_in.split(",")
r1,r2 = longest_word(l1)

print(f"{r1}\n{r2}")
