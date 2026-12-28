# Last updated: 28/12/2026 16:50:43
1class Solution:
2    roman_dict = {
3        'I': 1,
4        'IV': 4,
5        'V': 5,
6        'IX': 9,
7        'X': 10,
8        'XL': 40,
9        'L': 50,
10        'XC': 90, 
11        'C': 100,
12        'CD': 400,
13        'D': 500,
14        'CM': 900,
15        'M': 1000
16    }
17        
18    def romanToInt(self, s: str) -> int:
19        res = 0
20        i = 0
21        while i < len(s):
22            pair = s[i: i+2]
23            if pair in self.roman_dict.keys():
24                print(f"pair detected: {pair} res = {res}+ {self.roman_dict[pair]}")
25                res += self.roman_dict[pair]
26                i += 2
27            else:
28                print(f"1 Caracter! : {pair[0]} res = {res}+ {self.roman_dict[pair[0]]}")
29                
30                res += self.roman_dict[pair[0]]
31                i += 1
32        return res
33        