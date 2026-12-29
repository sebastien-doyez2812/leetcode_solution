# Last updated: 29/12/2026 17:18:24
1class MinStack:
2
3    def __init__(self):
4        self.stack = []
5        self._min_stack = []
6
7    def push(self, value: int) -> None:
8        self.stack.append(value)
9        if len(self._min_stack) == 0 or self._min_stack[-1] >= value:
10            self._min_stack.append(value)
11
12    def pop(self) -> None:
13        curr_value = self.stack.pop()
14        if len(self._min_stack)!= 0 and self._min_stack[-1] == curr_value:
15            self._min_stack.pop()
16
17
18    def top(self) -> int:
19        return self.stack[-1]
20
21    def getMin(self) -> int:
22        if len(self._min_stack) != 0:
23            return self._min_stack[-1]