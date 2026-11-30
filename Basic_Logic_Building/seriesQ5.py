c#!/usr/bin/python3

n = int(input("Enter the value to of terms to be generated : "))

sum = 0

# First method
for i in range(1,n+1):
    value = (10**i) -1
    print(value,end = " ")
    sum = sum + (10**i) - 1

print(f"\nSum of the Terms  : {sum}")

# Second Method
num = '9'
for i in range(1,n+1):
    print(num*i,end = " ")
print("\n")

