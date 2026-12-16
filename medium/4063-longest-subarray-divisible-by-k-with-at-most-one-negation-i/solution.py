class Solution:
    def longestSubarray(self, nums: list[int], k: int) -> int:
        n = len(nums)
        ans = 0

        for j in range(-1,n):
            total = 0
            seen = {0: -1}

            for i in range(n):
                val = -nums[i] if i == j else nums[i]
                total = (total + val) % k

                if total in seen:
                    ans = max(ans, i - seen[total])
                else:
                    seen[total] = i
            
        return ans
        