# Module 2 Practice Exercise

Goal is to print out the results of:
```
10 + 3
10 - 3
10 * 3
10 / 3
```

This can be accomplished by simply invoking `print()` 4 times, each with the relative expression.

A more fun (but hideously unsafe) solution is to use `eval()`.
We can construct strings that represent the expressions by defining `operators = '+-*/'` and looping through `operators`.
each time that we construct a string representation of an expression, `'10 + 3'` for example, we print that string, followed by `' = '`.
Finally we invoke `eval()` with the string representation of the expression. Eval will attempt to interpret the string as python code.
Note: eval is extremely unsafe, and should not be used in any situation where a user could arbitrarily define the input to `eval` in any way.

