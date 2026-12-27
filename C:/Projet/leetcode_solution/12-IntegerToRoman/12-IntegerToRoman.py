# Last updated: 27/12/2026 17:13:06
class Solution:
    def intToRoman(self, num: int) -> str:
        exposant = len(str(num))
        str_roman = ''
        roman = {
                    'M':	1000,
                    'CM':   900,
                    'D':	500,
                    'CD':   400,
                    'C':    100,
                    'XC':   90,
                    'L':    50,
                    'XL':   40,
                    'X':    10,
                    'IX':   9,
                    'V':    5,
                    'IV': 4,
                    'I':    1,
                }
        
        for key, value in roman.items():
            if num // value == 4:
                str_roman += 'I' + key
            elif num // value == 9:
                str_roman += 'I' + key
            else:
                for i in range(num // value):
                    str_roman += key

            num = num % value
        return str_roman