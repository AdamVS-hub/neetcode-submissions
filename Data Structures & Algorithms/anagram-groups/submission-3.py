class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        records = {}
        for i in range(0, len(strs)):
            alpha = [0]*26
            for j in strs[i]:
                idx = ord(j) - 97
                alpha[idx] += 1
            alpha = tuple(alpha)
            ls = records.get(alpha, 0)
            if ls != 0:
                ls.append(strs[i])
            else:
                records[alpha] = [strs[i]]

        output = []
        for i in records.values():
            output.append(i)
        return output