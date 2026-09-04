class Solution:
    def trap(self, height: List[int]) -> int:
        max_left = []
        max_right = []
        min_lr = []

        maxx = 0
        for h in height:
            max_left.append(maxx)
            if h > maxx:
                maxx = h
        maxx = 0
        for h in height[::-1]:
            max_right.append(maxx)
            if h > maxx:
                maxx = h
        
        min_lr = [min(x, y) for x, y in zip(max_left, max_right[::-1])]
        summ = 0
        for i in range(len(height)):
            clc = min_lr[i] - height[i]
            summ += clc if clc >= 0 else 0
        
        return summ