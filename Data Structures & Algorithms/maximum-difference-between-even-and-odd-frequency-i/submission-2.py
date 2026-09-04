class Solution:
    def maxDifference(self, s: str) -> int:
        freq = {}
        odd = []
        even = []

        for c in s:
            freq[c] = freq.get(c, 0) + 1

        for c in freq:
            if freq[c] % 2:
                odd.append(freq[c])
            else:
                even.append(freq[c])
        
        return max(odd) - min(even)
        
