print('ah... I was supposed to print the actual values of the expression, not the string of the expression itself...')
print(10 + 3)
print(10 - 3)
print(10 * 3)
print(10 / 3)

print('\njust for fun, lets use the super unsafe `eval` function')

operators = '+-*/'
for operator in operators:
    operation = f"10 {operator} 3"
    print(operation, " = ", eval(operation))
