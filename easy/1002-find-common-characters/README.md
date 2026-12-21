# Find Common Characters

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string array `words`, return *an array of all characters that show up in all strings within the *`words`* (including duplicates)*. You may return the answer in **any order**.

 

Original
Python3
**Example 1:**

```
Input: words = ["bella","label","roller"]
Output: ["e","l","l"]

```

**Example 2:**

```
Input: words = ["cool","lock","cook"]
Output: ["c","o"]

```

 

**Constraints:**

- 1 <= words.length <= 100
- 1 <= words[i].length <= 100
- words[i] consists of lowercase English letters.

## Solution

**Language:** Python  
**Runtime:** 8 ms (beats 73.97%)  
**Memory:** 19.3 MB (beats 57.74%)  
**Submitted:** 2026-12-21T09:50:23.020Z  

```py
from collections import Counter
class Solution:
    def commonChars(self, words: list[str]) -> list[str]:
        common = Counter(words[0])

        for word in words[1:]:
            common &= Counter(word)

        result = []

        for char, count in common.items():
            result.extend([char] * count)

        return result
        
```

---

[View on LeetCode](https://leetcode.com/problems/find-common-characters/)