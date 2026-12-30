# 3530. Maximum Profit from Valid Topological Order in DAG
# https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/description
'''
PROBLEM STATEMENT:

Given:
- directed acyclic graph DAG:
    - number of nodes = n
    - node labels = 0 to n - 1
    - representation:
        - edges: 2D integer array where
            - edges[i] = [ui, vi] indicates a directed edge from node ui to node vi
- score: integer array where
    - score[i] = score of node i

The nodes must be processed in a valid topological order. Each node is assigned a 1-based position in the processing order.
The profit is calculated by summing up the product of each node's score and its position in the ordering.

Return the max possible profit achievable with an optimal topological order.
A topological order of a DAG is a linear ordering of its nodes such that:
- For every directed edge u -> v, node u comes before node v in the ordering

Example 1:
    Input: n = 2, edges = [[0, 1]], score = [2, 3]
    Output: 8
    Explanation: 
        Node 1 depends on node 0 -> valid order = [0, 1] -> node 0 multiplier = 1, node 1 multiplier = 2
        result = sum(score * multiplier) = sum(2 * 1, 3 * 2) = 8 

Example 2:
    Input: n = 3, edges = [[0, 1], [0, 2]], score = [1, 6, 3]
    Output: 25
'''
from collections import defaultdict
from itertools import combinations
from typing import List

class Solution:
    def maxProfit(self, N: int, edges: List[List[int]], score: List[int]) -> int:
        INF = 10 ** 20
        adj_list = defaultdict(list)

        for u, v in edges:
            adj_list[v].append(u)

        ALL = (1 << N) - 1

        @cache
        def f(mask):
            if mask == ALL:
                return 0
            count = mask.bit_count() + 1

            best = -INF
            for v in range(N):
                if (mask & (1 << v)) == 0:
                    good = True
                    for u in adj_list[v]:
                        # the prereq still needs to be done
                        if (mask & (1 << u)) == 0:
                            good = False
                            break

                    if good:
                        best = max(best, f(mask | (1 << v)) + count * score[v])
            return best
        return f(0)

# I_A_W
class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        order_by_score = sorted(range(n), key=lambda i: score[i])
        reorder = [0] * n
        for new_idx, old_idx in enumerate(order_by_score):
            reorder[old_idx] = new_idx
        sorted_score = [score[i] for i in order_by_score]

        above = [0] * n
        below = [0] * n
        above_list: List[List[int]] = [[] for _ in range(n)]
        below_list: List[List[int]] = [[] for _ in range(n)]
        in_deg = [0] * n

        for u, v in edges:
            a, b = reorder[u], reorder[v]
            above[b] |= 1 << a
            below[a] |= 1 << b
            above_list[b].append(a)
            below_list[a].append(b)
            in_deg[b] += 1

        topo: List[int] = []
        ready = [i for i, d in enumerate(in_deg) if d == 0]
        while ready:
            a = ready.pop()
            topo.append(a)
            for b in below_list[a]:
                above[b] |= above[a]
                in_deg[b] -= 1
                if in_deg[b] == 0:
                    ready.append(b)

        for b in reversed(topo):
            for a in above_list[b]:
                below[a] |= below[b]

        for a, b in combinations(range(n), 2):
            if above[a] == above[b] and below[a] == below[b]:
                above[b] |= 1 << a

        full_mask = (1 << n) - 1
        dp = {full_mask: 0}

        for rem_count in range(n, 0, -1):
            pos = n - rem_count + 1
            next_dp: dict[int, int] = {}

            for rem_mask, cur_profit in dp.items():
                if rem_mask.bit_count() != rem_count:
                    continue

                for i in range(n):
                    bit = 1 << i
                    if (rem_mask & bit) and (rem_mask & above[i]) == 0:
                        nxt_mask = rem_mask ^ bit
                        cand = cur_profit + sorted_score[i] * pos
                        if nxt_mask not in next_dp or cand > next_dp[nxt_mask]:
                            next_dp[nxt_mask] = cand

            dp = next_dp

        return dp.get(0, 0)