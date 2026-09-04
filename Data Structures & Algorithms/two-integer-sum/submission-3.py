class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_map = {}

        for idx, n in enumerate(nums):
            hash_map[n] = idx
        
        for idx, n in enumerate(nums):
            if target - n in hash_map and hash_map[target - n] != idx:
                return [idx, hash_map[target - n]]
        
        return []