# N-Repeated Element in Size 2N Array

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are given an integer array `nums` with the following properties:

- `nums.length == 2 * n`.
- `nums` contains `n + 1` **unique** values, `n` of which occur **exactly once** in the array.
- Exactly one element of `nums` is repeated `n` times.

Return *the element that is repeated* `n` *times*.

 

Original
Python3
 **Example 1:** 

```
Input: nums = [1,2,3,3]
Output: 3

```

 **Example 2:** 

```
Input: nums = [2,1,2,5,3,2]
Output: 2

```

 **Example 3:** 

```
Input: nums = [5,1,5,2,5,3,5,4]
Output: 5

```

 

 **Constraints:** 

- `2 <= n <= 5000`
- `nums.length == 2 * n`
- `0 <= nums[i] <= 104`
- `nums` contains `n + 1` **unique** elements and one of them is repeated exactly `n` times.

## Solution

**Language:** Python  
**Runtime:** 9 ms (beats 27.49%)  
**Memory:** 20.4 MB (beats 51.12%)  
**Submitted:** 2026-12-31T06:11:46.160Z  

```py
from collections import Counter
class Solution:
    def repeatedNTimes(self, nums: list[int]) -> int:
        count = Counter(nums)
        for i,j in count.items():
            if  j >= 2:
                return i

        
```

---

[View on LeetCode](https://leetcode.com/problems/n-repeated-element-in-size-2n-array/)