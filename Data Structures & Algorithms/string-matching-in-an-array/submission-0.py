class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        result = []

        for i in range(len(words)):

            for word in words[:i]+words[i+1:]:
                if words[i] in word:
                    result.append(words[i])
                    break

        return result