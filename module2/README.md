# Module 2 Practice Exercise

Goal is to print out
```
10 + 3
10 - 3
10 * 3
10 / 3
```

This can be accomplished with a simple `print()` invocation. You have to either use `'''` multiline strings, or `\n` newline escape sequence to get the formatting correct. I am sure that there are more complex ways to force the expected formatting within the print, but I don't care much to find them.

The solution labeled "A more interesting solution" starts by defining the string `operators = '+-*/'`. We use a for loop to iterate through the `operators` string and interpolate each character into `"10 {operator} 3"`.

Lastly, I was reading about lists on [w3 schools](https://www.w3schools.com/python/python_lists_loop.asp) when I came across *list comprehension*.
List comprehension is a shorthand for using a `for` loop to iterate through a list. The syntax is interesting, and allows for concise (if not very readable...) processes on a list. It turns out that you can treat a string like a list, so list comprehension works on strings, too!
List comprehension reminds me of the suite of array methods that Javascript's standard library offers. I see how you could use list comprehension to recreate thinks like JS's `reduce` or `filter`.

Anyways, my attempt at list comprehension as a solution used the same `operators` string, and works effectively the exact same way as the for loop, just with a unique syntax!
