#!/usr/bin/python3

#  1,1,2,3,5,8,13,21,34,...

num = int(input("Enter the no of terms you want in the series : "))

sum = 0

f_list = []

for i in range(0,num):
    f_list.append(sum)
    print(sum)

    j = len(f_list)
    if len(f_list) > 3:
        sum = f_list[j-2] + f_list[j-1]
    else:
        f_list.append(1)
        sum = 1
