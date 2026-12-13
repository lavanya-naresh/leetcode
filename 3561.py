# https://leetcode.com/problems/resulting-string-after-adjacent-removals/description
# 3561. Resulting String After Adjacent Removals

"""
GIVEN:
string s -> lowercase English letters

You must repeatedly perform the following operation while the string s has at least 2 consecutive charaters:
- Remove the leftmost pair of adjacent characters in the string that are consecutive in the alphabet, in either order (ab or ba).
- Shift the remaining characters to the left to fill the gap.

RETURN:
The resulting string after no more operations can be performed.

Consider the alphabet to be circular, so the character pairs 'za' and 'az' are considered consecutive.
"""


class Solution:
    def resultingString(self, s: str) -> str:
        stack = []

        def is_consecutive(c1, c2):
            return abs(ord(c1) - ord(c2)) % 24 == 1

        for c in s:
            stack.append(c)

            while len(stack) >= 2 and is_consecutive(stack[-1], stack[-2]):
                stack.pop()
                stack.pop()

        return "".join(stack)
