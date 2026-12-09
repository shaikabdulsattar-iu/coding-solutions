# Number of Subarrays With GCD Equal to K

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an integer array `nums` and an integer `k`, return  *the number of  **subarrays**  of* `nums` *where the greatest common divisor of the subarray's elements is* `k`.

A  **subarray**  is a contiguous non-empty sequence of elements within an array.

The  **greatest common divisor of an array**  is the largest integer that evenly divides all the array elements.

 

Original
Python3
 **Example 1:** 

```
Input: nums = [9,3,1,2,6,3], k = 3
Output: 4
Explanation: The subarrays of nums where 3 is the greatest common divisor of all the subarray's elements are:
- [9,3,1,2,6,3]
- [9,3,1,2,6,3]
- [9,3,1,2,6,3]
- [9,3,1,2,6,3]

```

 **Example 2:** 

```
Input: nums = [4], k = 7
Output: 0
Explanation: There are no subarrays of nums where 7 is the greatest common divisor of all the subarray's elements.

```

 

 **Constraints:** 

- 1 <= nums.length <= 1000
- 1 <= nums[i], k <= 109

## Solution

**Language:** Python  
**Runtime:** 204 ms (beats 17.39%)  
**Memory:** 19.4 MB (beats 30.75%)  
**Submitted:** 2026-12-09T05:15:46.670Z  

```py
class Solution:
    def subarrayGCD(self, nums: List[int], k: int) -> int:
        count = 0
        
        import math

        for i in range(len(nums)):
            GCD = nums[i]
            for j in range(i,len(nums)):
                GCD = math.gcd(GCD,nums[j])
                if GCD == k:
                    count += 1

        return count
```

---

[View on LeetCode](https://leetcode.com/problems/number-of-subarrays-with-gcd-equal-to-k/)