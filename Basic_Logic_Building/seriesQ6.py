#!/usr/bin/python3

# QUESTION : Write a program in python to display the sum of the series [ 1+x+x^2/2!+x^3/3!+....]

num = int(input("Enter a value to generate the terms : "))
x = int(input("Enter a number for x : "))

def fact(a):
    if a == 0 or a == 1:
        return 1
    else:
        result = a * fact(a-1)
        return result

sum = 0

for i in range(0,num):
    sum = sum + (x**i)/fact(i)

print(sum)
