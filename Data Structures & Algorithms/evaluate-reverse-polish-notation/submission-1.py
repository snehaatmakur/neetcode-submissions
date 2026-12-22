import operator
from typing import List

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        ops = {
            "+": operator.add,
            "-": operator.sub,
            "*": operator.mul,
            "/": lambda a, b: int(a / b),
        }

        stack = []

        for c in tokens:
            if c in ops:
                b = stack.pop()
                a = stack.pop()
                num = ops[c](a, b)
                stack.append(num)
            else:
                stack.append(int(c))

        return stack[0]
