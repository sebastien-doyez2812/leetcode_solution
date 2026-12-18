# Last updated: 18/12/2026 11:47:09
class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        ptr1 = 0
        ptr2 = 0 

        for idx, caracter in enumerate(s):
            found = False
            for idx2, next_carac in enumerate(t[ptr1:]):
                if next_carac == caracter:
                    ptr2 += idx2 + 1
                    ptr1 = ptr2
                    
                    found = True
                    break
            if not found:
                return False
        return True
        