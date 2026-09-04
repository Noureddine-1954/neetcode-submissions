class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i = 0
        j = len(numbers) - 1
        indices = [0, 0]
        while i < j:
            while numbers[j] + numbers[i] > target:
                j -= 1
            while numbers[j] + numbers[i] < target:
                i += 1
            if numbers[j] + numbers[i] == target:
                return [i+1, j+1]
        return indices
