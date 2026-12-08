from functools import cmp_to_key
from typing import List

class Solution:
    def largestNumber(self, nums: List[int]) -> str:
        # 1. Convert numbers to strings so we can concatenate them
        strs = [str(n) for n in nums]

        # 2. Comparator: decides the order of two strings a and b
        def compare(a, b):
            if a + b > b + a:
                return -1   # a should come first
            elif a + b < b + a:
                return 1    # b should come first
            return 0        # either order gives the same result

        # 3. Sort using our custom rule
        strs.sort(key=cmp_to_key(compare))

        # 4. Handle the all-zeros case
        if strs[0] == "0":
            return "0"

        # 5. Join into the final answer
        return "".join(strs)