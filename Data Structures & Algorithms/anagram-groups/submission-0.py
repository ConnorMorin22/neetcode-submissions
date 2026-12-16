class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        values = {}

        for i, value in enumerate(strs):
            value = "".join(sorted(value))

            if value not in values:
                values[value] = []

            values[value].append(strs[i])

        return list(values.values())

