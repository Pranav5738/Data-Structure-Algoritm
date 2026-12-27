from typing import List

class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        ans = 0

        # Downward pyramids
        dp = [0] * n

        for i in range(m - 1, -1, -1):
            curr = [0] * n

            for j in range(n):
                if grid[i][j] == 1:
                    if 0 < j < n - 1:
                        curr[j] = 1 + min(
                            dp[j - 1], dp[j], dp[j + 1]
                        )
                    else:
                        curr[j] = 1

                    ans += curr[j] - 1

            dp = curr

        # Upward pyramids
        dp = [0] * n

        for i in range(m):
            curr = [0] * n

            for j in range(n):
                if grid[i][j] == 1:
                    if 0 < j < n - 1:
                        curr[j] = 1 + min(
                            dp[j - 1], dp[j], dp[j + 1]
                        )
                    else:
                        curr[j] = 1

                    ans += curr[j] - 1

            dp = curr

        return ans