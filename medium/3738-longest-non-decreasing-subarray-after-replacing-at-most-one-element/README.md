# Longest Non-Decreasing Subarray After Replacing at Most One Element

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are given an integer array `nums`.

You are allowed to replace **at most** one element in the array with any other integer value of your choice.

Return the length of the **longest non-decreasing subarray** that can be obtained after performing at most one replacement.

An array is said to be **non-decreasing** if each element is greater than or equal to its previous one (if it exists).

 

Original
Python3
**Example 1:**

**Input:** nums = [1,2,3,1,2]

**Output:** 4

**Explanation:**

Replacing `nums[3] = 1` with 3 gives the array [1, 2, 3, 3, 2].

The longest non-decreasing subarray is [1, 2, 3, 3], which has a length of 4.

**Example 2:**

**Input:** nums = [2,2,2,2,2]

**Output:** 5

**Explanation:**

All elements in `nums` are equal, so it is already non-decreasing and the entire `nums` forms a subarray of length 5.

 

**Constraints:**

- 1 <= nums.length <= 105
- -109 <= nums[i] <= 109​​​​​​​

## Solution

**Language:** Python  
**Runtime:** 440 ms (beats 37.68%)  
**Memory:** 36 MB (beats 14.35%)  
**Submitted:** 2026-12-27T18:23:24.252Z  

```py
from typing import List

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        left = [1] * n
        right = [1] * n

        # Longest non-decreasing subarray ending at i
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        # Longest non-decreasing subarray starting at i
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(left)

        # Try replacing every index
        for i in range(n):
            a = left[i - 1] if i > 0 else 0
            b = right[i + 1] if i < n - 1 else 0

            if i > 0 and i < n - 1 and nums[i - 1] > nums[i + 1]:
                ans = max(ans, a + 1, b + 1)
            else:
                ans = max(ans, a + b + 1)

        return ans
```

---

[View on LeetCode](https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/)