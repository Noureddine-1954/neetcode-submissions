class Solution:
    def largestUniqueNumber(self, nums: List[int]) -> int:
        freq = {}
        most = -1

        for n in nums:
            freq[n] = freq.get(n, 0) + 1

        for e in freq:
            if freq[e] < 2 and e > most:
                most = e

        return most