# 3842. Toggle Light Bulbs
# https://leetcode.com/problems/toggle-light-bulbs/description

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        f = Counter(bulbs)
        sb = SortedList()
        for bulb, appears in f.items():
            if appears % 2:
                sb.add(bulb)
        return list(sb)