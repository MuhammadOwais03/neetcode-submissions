class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        if len(s2) < 3:
            if len(s2) > len(s1):
                return True if s1 in s2 else False
            return sorted(s1) == sorted(s2)
        
        l, r = 0, len(s1)
        

        while r <= len(s2):
            
            s = s2[l:r]
            c = 0
            
            if sorted(s) == sorted(s1):
                return True
            
            l += 1
            r += 1
        return False