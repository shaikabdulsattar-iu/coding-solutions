# Q1. Sum of Integer Scores

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are given an array of integers `nums`.

To find the **score** of an integer, add up each digit every time it appears, but only for digits that appear **at least** twice. If no digit appears **at least** twice, the score is 0.

Return the sum of the scores of all integers in `nums`.

 

Original
Python3
 **Example 1:** 

 **Input:** nums = [121,345,777]

 **Output:** 23

 **Explanation:** 

- For 121, digit 1 appears twice, so its score is `1 + 1 = 2`.
- For 345, no digit appears at least twice, so its score is 0.
- For 777, digit 7 appears three times, so its score is `7 + 7 + 7 = 21`.

The total score is `2 + 0 + 21 = 23`.

 **Example 2:** 

 **Input:** nums = [100,2112]

 **Output:** 6

 **Explanation:** 

- For 100, digit 0 appears twice, so its score is `0 + 0 = 0`.
- For 2112, digits 1 and 2 each appear twice, so its score is `1 + 1 + 2 + 2 = 6`.

The total score is `0 + 6 = 6`.

 

 **Constraints:** 

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 10​​​​​​​9`

## Solution

**Language:** Python  
**Runtime:** 57 ms (beats 0.00%)  
**Memory:** 19.5 MB (beats 0.00%)  
**Submitted:** 2027-01-02T15:15:18.929Z  

```py
from collections import Counter
class Solution:
    def scoresSum(self, nums: list[int]) -> int:
        def switched(n):
            l = []
            while n > 0:
                dig = n % 10
                l.append(dig)
                n = n//10
            count = Counter(l)
            score = 0
            for i,j in count.items():
                if j >= 2:
                    score += i * j
            return score        
        total = 0        
        for i in nums:
            total += switched(i)
        return total    
            
        
```

---

[View on LeetCode](https://leetcode.com/problems/sum-of-integer-scores/)