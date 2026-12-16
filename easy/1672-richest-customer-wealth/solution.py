class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        max_wealth = 0

        for customer in accounts:
            total = sum(customer)
            max_wealth = max(max_wealth, total)
        
        return max_wealth
        