class Solution:
    def findLucky(self, arr: List[int]) -> int:
        freq = {}
        largest = -1
        for n in arr:
            freq[n] = freq.get(n, 0) + 1
        for n in freq:
            if freq[n] == n and n > largest:
                largest = n
        return largest