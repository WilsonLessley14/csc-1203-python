# Module 3 Practice Exercise

Exercise is:

```
Define a number 10 and then use if-else statements to check whether it is positive, negative, or zero. The output will be "The number is positive." since 10 is greater than 0.
```

I don't really know how to make this one fancy. I think I will put my refutation of quiz question #7 in here instead.

If you look at the screenshot in this directory named @module_3_quiz_problem_incorrect.png, you will see a question that I got incorrect.

```
Q. Which of the following are used to exit out of a loop?

a - break, continue, pass
b - just pass
c - just break
d - just continue
```
I put `c - just break`, which was marked as incorrect. The correct answer is, apparently, `a - break, continue, pass`

I think that this is incorrect. The question asking which of the keywords _exits out of a loop_, and `break` is the only keyword that ends a loop, where `continue` just skips the current iteration (ending the loop ONLY if the `continue`'d iteration is the final iteration), and `pass` has nothing to do with flow control, as the keyword is purely used like a `null` operation. `pass` is used when you have a block of code that requires definition, but you are not ready to actually implement that block.

For example, if we iterate through and print 10 numbers:
```
[nix-shell:~]$ cat test.py 
for i in range(10):
    print(i, end=' ')


[nix-shell:~]$ python test.py 
0 1 2 3 4 5 6 7 8 9
```
We get the plain output of all 10 digits.

if we add a `break` statement, we end the loop prematurely
```
[nix-shell:~]$ cat test.py 
for i in range(10):
    if i == 4:
        break
    print(i, end=' ')


[nix-shell:~]$ python test.py 
0 1 2 3
```
Clearly `break` is used to exit out of a loop.

```
[nix-shell:~]$ cat test.py 
for i in range(10):
    if i == 4:
       continue 
    print(i, end=' ')

[nix-shell:~]$ python test.py 
0 1 2 3 5 6 7 8 9
```
notice how `4` is missing, as the 4th iteration is the one that was `continue`'d
    
Finally, `pass` has nothing to do with flow control.

if we try to run:
```python
[nix-shell:~]$ cat test.py 
for i in range(10):
    if i == 4:

    print(i, end=' ')


[nix-shell:~]$ python test.py 
  File "/Users/wlessley/test.py", line 4
    print(i, end=' ')
    ^^^^^
IndentationError: expected an indented block after 'if' statement on line 2
```

here we can see an IndentationError because of the undefined `if` block.

alternatively, if we add in a `pass` command:
```
[nix-shell:~]$ cat test.py 
for i in range(10):
    if i == 4:
        pass

    print(i, end=' ')


[nix-shell:~]$ python test.py 
0 1 2 3 4 5 6 7 8 9
```
Then the for loop executes as expected. Clearly, pass is not being used to exit out of the loop.
