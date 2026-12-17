#!/usr/bin/python3
original_list = [2, 8, 9, 48, 8, 22, -12, 2]
new_list = []
for i in original_list:
    if i > 5:
        i += 2
        new_list.append(i)

new_list=set(new_list)
print(original_list)
print(new_list)