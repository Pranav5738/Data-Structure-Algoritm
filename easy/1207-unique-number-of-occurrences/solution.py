class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:

        frequency = {}
        for num in arr:
            frequency[num] = frequency.get(num, 0) + 1

        counts = frequency.values()

        return len(counts) == len(set(counts))
        