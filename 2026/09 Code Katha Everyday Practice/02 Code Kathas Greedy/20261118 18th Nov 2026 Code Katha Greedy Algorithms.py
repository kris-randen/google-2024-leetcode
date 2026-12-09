"""

Code Katha Greedy 18th Nov 2026

"""


from __future__ import annotations
from typing import List


"""

55. Jump Game
https://leetcode.com/problems/jump-game/description/

Solved
Medium

You are given an integer array nums. You are initially positioned at the array's first index, and each element in the array represents your maximum jump length at that position.

Return true if you can reach the last index, or false otherwise.



Example 1:

Input: nums = [2,3,1,1,4]
Output: true
Explanation: Jump 1 step from index 0 to 1, then 3 steps to the last index.
Example 2:

Input: nums = [3,2,1,0,4]
Output: false
Explanation: You will always arrive at index 3 no matter what. Its maximum jump length is 0, which makes it impossible to reach the last index.


Constraints:

1 <= nums.length <= 104
0 <= nums[i] <= 105

"""


def can_reach(steps: List) -> bool:
    reach = 0

    for i, step in enumerate(steps):
        if i > reach:
            return False
        reach = max(reach, i + step)

    return True


"""

45. Jump Game II
https://leetcode.com/problems/jump-game-ii/

Solved
Medium

You are given a 0-indexed array of integers nums of length n. You are initially positioned at index 0.

Each element nums[i] represents the maximum length of a forward jump from index i. In other words, if you are at index i, you can jump to any index (i + j) where:

0 <= j <= nums[i] and
i + j < n
Return the minimum number of jumps to reach index n - 1. The test cases are generated such that you can reach index n - 1.



Example 1:

Input: nums = [2,3,1,1,4]
Output: 2
Explanation: The minimum number of jumps to reach the last index is 2. Jump 1 step from index 0 to 1, then 3 steps to the last index.
Example 2:

Input: nums = [2,3,0,1,4]
Output: 2


Constraints:

1 <= nums.length <= 104
0 <= nums[i] <= 1000
It's guaranteed that you can reach nums[n - 1].

"""


def min_jumps(steps: List[int]) -> int:
    n, jumps, current_end, farthest = len(steps), 0, 0, 0

    for i in range(n - 1):
        farthest = max(farthest, i + steps[i])

        if i == current_end:
            jumps += 1
            current_end = farthest

    return jumps