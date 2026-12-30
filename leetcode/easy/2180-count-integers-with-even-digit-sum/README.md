# Count Integers With Even Digit Sum

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a positive integer `num`, return *the number of positive integers **less than or equal to*** `num` *whose digit sums are **even***.

The **digit sum** of a positive integer is the sum of all its digits.

 

Original
Python3
 **Example 1:** 

```
Input: num = 4
Output: 2
Explanation:
The only integers less than or equal to 4 whose digit sums are even are 2 and 4.    

```

 **Example 2:** 

```
Input: num = 30
Output: 14
Explanation:
The 14 integers less than or equal to 30 whose digit sums are even are
2, 4, 6, 8, 11, 13, 15, 17, 19, 20, 22, 24, 26, and 28.

```

 

 **Constraints:** 

- `1 <= num <= 1000`

## Solution

**Language:** Python  
**Runtime:** 4 ms (beats 77.17%)  
**Memory:** 19.3 MB (beats 26.60%)  
**Submitted:** 2026-12-30T13:25:48.080Z  

```py
class Solution:
    def countEven(self, num: int) -> int:
        def digit_sum(n):
            total = 0
            while n > 0:
                total += n % 10  
                n //= 10          
            return total

        count = 0
        for i in range(1, num + 1):
            if digit_sum(i) % 2 == 0:
                count += 1
        return count

```

---

[View on LeetCode](https://leetcode.com/problems/count-integers-with-even-digit-sum/)