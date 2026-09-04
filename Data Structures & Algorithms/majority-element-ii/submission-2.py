class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        freq = {}
        lim = len(nums) // 3
        reach = []
        seen = set()

        for n in nums:
            freq[n] = freq.get(n, 0) + 1
            if freq[n] > lim and n not in seen:
                reach.append(n)
                seen.add(n)

        return reach