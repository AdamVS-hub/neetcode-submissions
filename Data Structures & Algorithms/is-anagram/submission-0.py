class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        record_t, record_s = {}, {}
        for i in s:
            record_s[i] = record_s.get(i, 0) + 1
        for i in t:
            record_t[i] = record_t.get(i, 0) + 1
        return record_s == record_t
        
