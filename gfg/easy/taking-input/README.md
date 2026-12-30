# Taking Input

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You need to perform three separate tasks based on the given input:

- **String Input and Print:** Read a string s (which may contain spaces) and print it as it is.
- **Integer Input and Print:** Read an integer n and print it without any change.
- **Float Input and floor Print:** Read a floating-point number as input, take its floor value, and print as an integer.

 **Examples:** 

```
Input: s = "Hello", n = 20, f = 5.5
Output: 
Hello
20
5
Explanation: 
The string Hello is printed as it is.
The integer 20 is printed without any change.
For floating-point number 5.5, its floor value 5 is printed.
``` ```
Input: s = "GfG", n = 30, f = 8.5
Output: 
GfG
30
8
Explanation: 
The string GfG is printed as it is.
The integer 30 is printed without any change.
For floating-point number 8.5, its floor value 8 is printed.
```

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-30T09:09:20.744Z  

```py
import math

# s to store string
# n to store integer
# f to store float
# ff  # To Store floor of float variable f

# code here
s = input()
n = int(input())
f = float(input())
ff = math.floor(f)
print(s)
print(n)
print(ff)

```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/taking-input/1)