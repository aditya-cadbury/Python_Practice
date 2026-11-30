#!/usr/bin/python3

# Write a Python program to find the difference between consecutive numbers in a given list.

l1_in = input("Enter Comma Seperated Values : ")
l1 = l1_in.split(",")

diff_l1 = []

diff = 0

for i in range(1,len(l1)):
    diff = abs(int(l1[i-1]) - int(l1[i]))
    diff_l1.append(diff)

print(diff_l1)
