# Maximum Product of Three Numbers

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are given an integer array `nums`.

Find three numbers whose product is **maximum** and return the **maximum** product.

 

Original
Python3
 **Example 1:** 

 **Input:** nums = [1,2,-3]

 **Output:** -6

 **Explanation:** 

The only three numbers are 1, 2, and -3, so the maximum product is `1 *2* -3 = -6`.

 **Example 2:** 

 **Input:** nums = [1,2,3,4]

 **Output:** 24

 **Explanation:** 

The largest product comes from the three greatest numbers: `2 *3* 4 = 24`.

 **Example 3:** 

 **Input:** nums = [-1,-2,-3]

 **Output:** -6

 **Explanation:** 

The only three numbers are -1, -2, and -3, so the maximum product is `(-1) *(-2)* (-3) = -6`.

 

 **Constraints:** 

- `3 <= nums.length <= 104`
- `-1000 <= nums[i] <= 1000`

## Solution

**Language:** Python  
**Runtime:** 19 ms (beats 78.68%)  
**Memory:** 20.5 MB (beats 11.24%)  
**Submitted:** 2026-12-24T06:33:06.834Z  

```py
import math

class Solution:
    def maximumProduct(self, nums: list[int]) -> int:
        nums.sort()
        return max(math.prod(nums[-3:]), nums[0] * nums[1] * nums[-1])
        
```

---

[View on LeetCode](https://leetcode.com/problems/maximum-product-of-three-numbers/)