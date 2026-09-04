class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        lib = {}

        for s in strs:
            key = tuple(sorted(s))
            if (key not in lib):
                lib[key] = []
            lib[key].append(s)
                
        return (list(lib.values()))