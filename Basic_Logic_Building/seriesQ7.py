#!/usr/bin/python3

# Write a program in python to find the sum of the series [ x - x^3 + x^5 –x^7+x^9-x^11+ ......].

num = int(input("Enter the size of the series that you require : "))

x = int(input("Enter the Value of x : "))

sum = 0

counter = 0

for i in range(0,num):
    pow = (2*i) + 1
    counter = counter + 1
    if counter%2 != 0:
        sum = sum + x**pow
    else:
        sum = sum - x**pow


print(sum)
