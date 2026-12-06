class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        count_s = {}
        for cs in s:
            count_s[cs] = count_s.get(cs,0) +1
        count_t = {}
        for ct in t:
            count_t[ct] = count_t.get(ct,0)+1
        return count_s == count_t
        
        