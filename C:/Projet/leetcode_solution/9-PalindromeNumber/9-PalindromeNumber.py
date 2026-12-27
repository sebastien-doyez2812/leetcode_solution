# Last updated: 27/12/2026 11:19:28
class Solution(object):
    def isPalindrome(self, x):
        x_char = str(x)
        ptr1 =0
        ptr2 = len(x_char) -1
        
        while ptr1 < ptr2:
            if x_char[ptr1] != x_char[ptr2]:
                return False
            ptr1 +=1
            ptr2 -=1
        return True
        