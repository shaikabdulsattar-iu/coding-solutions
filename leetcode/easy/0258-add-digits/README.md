# Add Digits

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer `num`, repeatedly add all its digits until the result has only one digit, and return it.

 

Original
Python3
 **Example 1:** 

```
Input: num = 38
Output: 2
Explanation: The process is
38 --> 3 + 8 --> 11
11 --> 1 + 1 --> 2 
Since 2 has only one digit, return it.

```

 **Example 2:** 

```
Input: num = 0
Output: 0

```

 

 **Constraints:** 

- `0 <= num <= 231 - 1`

 

 **Follow up:** Could you do it without any loop/recursion in `O(1)` runtime?

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 19.2 MB (beats 24.55%)  
**Submitted:** 2026-12-25T10:38:10.407Z  

```py

class Solution:
    def addDigits(self, num: int) -> int:
        def add(n: int) -> int:
            sum_ = 0
            while n > 0:
                sum_ += n % 10
                n = n // 10
            return sum_

        while num >= 10:
            num = add(num)
        return num
```

---

[View on LeetCode](https://leetcode.com/problems/add-digits/)