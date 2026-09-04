import random

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        lib = {}
        
        for n in nums:
            if n not in lib:
                lib[n] = 0
            lib[n] += 1
        
        out = []
        for i in range(k):
            max = random.choice(list(lib.keys()))
            for n in lib:
                if lib[max] < lib[n]:
                    max = n
            out.append(max)
            del lib[max]
        
        return out