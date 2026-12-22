class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = {}
        for x in strs:
            temp = "".join(sorted(x))
            if temp not in result:
                result[temp] = []
            result[temp].append(x)

        return list(result.values())