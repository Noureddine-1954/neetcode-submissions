class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_count = 0
        count = 0
        i = 0

        while i < len(s):
            count = 0
            seen = {}
            j = i
            while j < len(s):
                if s[j] in seen:
                    break
                else:
                    count += 1
                    seen[s[j]] = 1
                j += 1
            if max_count < count:
                max_count = count
            if max_count > len(s)/2:
                return max_count
            i += 1

        if count > max_count:
            return count
        else:
            return max_count