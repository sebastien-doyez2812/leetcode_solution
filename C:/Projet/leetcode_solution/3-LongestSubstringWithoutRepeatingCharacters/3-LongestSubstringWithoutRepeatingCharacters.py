# Last updated: 27/12/2026 16:23:10
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0
        window = []
        max_substring = 1
        for letter in s:
            # print(f"current letter: {letter}; window = {window}")
            if letter not in window:
                window.append(letter)
                # print(window)
                if len(window) > max_substring:
                    print(window)
                    max_substring = len(window)
            else:
                pos = window.index(letter)
                # print(window + [letter])
                window = window[pos+1:] + [letter]
        print(f"window final  = {window} et {max_substring}")
        
        return max(max_substring, len(window))

        