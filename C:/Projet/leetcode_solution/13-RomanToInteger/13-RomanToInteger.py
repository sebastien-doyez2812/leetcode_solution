# Last updated: 29/12/2026 11:13:55
class Solution:
    roman_dict = {
        'I': 1,
        'IV': 4,
        'V': 5,
        'IX': 9,
        'X': 10,
        'XL': 40,
        'L': 50,
        'XC': 90, 
        'C': 100,
        'CD': 400,
        'D': 500,
        'CM': 900,
        'M': 1000
    }
        
    def romanToInt(self, s: str) -> int:
        res = 0
        i = 0
        while i < len(s):
            pair = s[i: i+2]
            if pair in self.roman_dict.keys():
                print(f"pair detected: {pair} res = {res}+ {self.roman_dict[pair]}")
                res += self.roman_dict[pair]
                i += 2
            else:
                print(f"1 Caracter! : {pair[0]} res = {res}+ {self.roman_dict[pair[0]]}")
                
                res += self.roman_dict[pair[0]]
                i += 1
        return res
        