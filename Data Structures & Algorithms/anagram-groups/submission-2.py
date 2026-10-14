class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        output = []
        if not str:
            return output
        if len(strs) == 1:
            output.append(strs)
            return output
        
        records = {}
        for i in range(len(strs)):
            sort_key = "".join(sorted(strs[i]))
            value_list = records.get(sort_key, -1)
            if value_list == -1:
                records[sort_key] = []
            records[sort_key].append(strs[i])
        for i in records.values():
            output.append(i)
        return output
            
