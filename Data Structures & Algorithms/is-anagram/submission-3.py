class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_sort = sorted(list(s))
        t_sort = sorted(list(t))
        
        if s_sort == t_sort:
            return True

        return False