# 1201. Ugly number III
# https://leetcode.com/problems/ugly-number-iii/description
'''
An ugly number is a positive integer that is divisible by a, b or c.
Given 4 integers n, a, b and c return the nth ugly number.

Example:
1.  Input: n = 3, a = 2, b = 3, c = 5
    Output: 4

2. Input: n = 4, a = 2, b = 3, c = 4
    Output: 6
'''
from math import lcm
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # binary search, inclusion exclusion principle
        l, r = 1, 10 ** 12

        def isGreaterThanNthNumber(x):
            """
            Determines whether there are at least n ugly numbers before x.
            """
            total = 0
            
            total += (x // a) + (x // b) + (x // c)
            total -= (x // lcm(a, b)) + (x // lcm(a, c)) + (x // lcm(b, c))
            total += (x // lcm(a, b, c))

            return total >= n


        
        while l < r:
            mid = (l + r) // 2
            if isGreaterThanNthNumber(mid):
                r = mid
            else:
                l = mid + 1
        return l