class Solution:
    def calculateTime(self, key: str, word: str) -> int:
        current = 0
        target = 0
        time = 0

        for c in word:
            target = key.index(c)
            time += abs(target - current)
            current = target

        return time