# Convert a Number to Hexadecimal

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a 32-bit integer `num`, return *a string representing its hexadecimal representation*. For negative integers, two’s complement method is used.

All the letters in the answer string should be lowercase characters, and there should not be any leading zeros in the answer except for the zero itself.

 **Note:** You are not allowed to use any built-in library method to directly solve this problem.

 

Original
Python3
 **Example 1:** 

```
Input: num = 26
Output: "1a"

```

 **Example 2:** 

```
Input: num = -1
Output: "ffffffff"

```

 

 **Constraints:** 

- `-231 <= num <= 231 - 1`

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 19.3 MB (beats 6.85%)  
**Submitted:** 2026-12-29T16:11:09.775Z  

```py
class Solution:
    def toHex(self, num: int) -> str:
        if num < 0:
            num = int(2 ** 32 + num)
        elif(num == 0):
            return "0"

        hexString = ""

        while(num != 0):

            remainder = num % 16
            
            if(remainder < 10):
                hexString += str(remainder)
            elif(remainder == 10):
                hexString += 'a'
            elif(remainder == 11):
                hexString += 'b'
            elif(remainder == 12):
                hexString += 'c'
            elif(remainder == 13):
                hexString += 'd'
            elif(remainder == 14):
                hexString += 'e'
            elif(remainder == 15):
                hexString += 'f'

            num //= 16
        
        return hexString[-1::-1]
```

---

[View on LeetCode](https://leetcode.com/problems/convert-a-number-to-hexadecimal/)