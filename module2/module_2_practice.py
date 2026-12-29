print('minimum required for the assignment')
print('10 + 3\n10 - 3\n10 * 3\n10 / 3')

print('\na more interesting solution')
operators = '+-*/'

for operator in operators:
    print(f"10 {operator} 3")


print('\nlets try list comprehension')
[print(f"10 {operator} 3") for operator in operators]
