"""

Code Katha 6th Dec 2026 Dynamic Programming

"""

"""

198. House Robber
Solved
Medium

https://leetcode.com/problems/house-robber/description/

You are a professional robber planning to rob houses along a street. Each house has a certain amount of money stashed, the only constraint stopping you from robbing each of them is that adjacent houses have security systems connected and it will automatically contact the police if two adjacent houses were broken into on the same night.

Given an integer array nums representing the amount of money of each house, return the maximum amount of money you can rob tonight without alerting the police.

Example 1:

Input: nums = [1,2,3,1]
Output: 4
Explanation: Rob house 1 (money = 1) and then rob house 3 (money = 3).
Total amount you can rob = 1 + 3 = 4.
Example 2:

Input: nums = [2,7,9,3,1]
Output: 12
Explanation: Rob house 1 (money = 2), rob house 3 (money = 9) and rob house 5 (money = 1).
Total amount you can rob = 2 + 9 + 1 = 12.

Constraints:

1 <= nums.length <= 100
0 <= nums[i] <= 400

"""

def max_loot(values: List[int]) -> int:
    n = len(values)
    dp = [0] * (n + 2)

    for i in reversed(range(n)):
        dp[i] = max(
            values[i] + dp[i + 2],
            dp[i + 1]
        )

    return dp[0]

"""

213. House Robber II
Solved
Medium

https://leetcode.com/problems/house-robber-ii/description

You are a professional robber planning to rob houses along a street. Each house has a certain amount of money stashed. All houses at this place are arranged in a circle. That means the first house is the neighbor of the last one. Meanwhile, adjacent houses have a security system connected, and it will automatically contact the police if two adjacent houses were broken into on the same night.

Given an integer array nums representing the amount of money of each house, return the maximum amount of money you can rob tonight without alerting the police.

Example 1:

Input: nums = [2,3,2]
Output: 3
Explanation: You cannot rob house 1 (money = 2) and then rob house 3 (money = 2), because they are adjacent houses.
Example 2:

Input: nums = [1,2,3,1]
Output: 4
Explanation: Rob house 1 (money = 1) and then rob house 3 (money = 3).
Total amount you can rob = 1 + 3 = 4.
Example 3:

Input: nums = [1,2,3]
Output: 3

Constraints:

1 <= nums.length <= 100
0 <= nums[i] <= 1000

"""

def max_loot(values: List[int]) -> int:
    n = len(values)
    dp = [0] * (n + 2)

    for i in reversed(range(n)):
        dp[i] = max(
            values[i] + dp[i + 2],
            dp[i + 1]
        )

    return dp[0]

def circular_loot(values: List[int]) -> int:
    rob_first = values[0] + max_loot(values[2:-1])
    skip_first = max_loot(values[1:])
    return max(rob_first, skip_first)

"""

337. House Robber III
Solved
Medium

https://leetcode.com/problems/house-robber-iii/description

The thief has found himself a new place for his thievery again. There is only one entrance to this area, called root.

Besides the root, each house has one and only one parent house. After a tour, the smart thief realized that all houses in this place form a binary tree. It will automatically contact the police if two directly-linked houses were broken into on the same night.

Given the root of the binary tree, return the maximum amount of money the thief can rob without alerting the police.



Example 1:


Input: root = [3,2,3,null,3,null,1]
Output: 7
Explanation: Maximum amount of money the thief can rob = 3 + 3 + 1 = 7.
Example 2:


Input: root = [3,4,5,1,3,null,1]
Output: 9
Explanation: Maximum amount of money the thief can rob = 4 + 5 = 9.


Constraints:

The number of nodes in the tree is in the range [1, 104].
0 <= Node.val <= 104

"""


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

def max_loot_tree(root: Optional[TreeNode]) -> int:
    memo = {}

    def dfs(node: Optional[TreeNode], cant_rob: bool) -> int:
        if not node:
            return 0

        key = (id(node), cant_rob)
        if key in memo:
            return memo[key]

        rob = node.val + dfs(node.left, True) + dfs(node.right, True)
        skip = dfs(node.left, False) + dfs(node.right, False)

        memo[key] = skip if cant_rob else max(rob, skip)
        return memo[key]

    return dfs(root, False)

"""

5. Longest Palindromic Substring
Solved
Medium

https://leetcode.com/problems/longest-palindromic-substring/

Given a string s, return the longest palindromic substring in s.



Example 1:

Input: s = "babad"
Output: "bab"
Explanation: "aba" is also a valid answer.
Example 2:

Input: s = "cbbd"
Output: "bb"


Constraints:

1 <= s.length <= 1000
s consist of only digits and English letters.

"""


def palindromic_substrings(s: str) -> List[List[bool]]:
    n = len(s)
    dp = [[i == j for j in range(n)] for i in range(n)]

    for d in range(2, n + 1):
        for i in range(n - d + 1):
            j = i + d - 1
            dp[i][j] = (
                    s[i] == s[j] and
                    (
                            d == 2 or
                            dp[i + 1][j - 1]
                    )
            )

    return dp


def length(p) -> int:
    return p[1] - p[0] + 1


def longest_palindromic_substring(s: str) -> str:
    dp = palindromic_substrings(s)
    n, best = len(s), (0, 0)

    for i in range(n):
        for j in range(i, n):
            if dp[i][j] and length(best) < length((i, j)):
                best = i, j

    return s[best[0]: best[1] + 1]


"""

647. Palindromic Substrings
Solved
Medium

https://leetcode.com/problems/palindromic-substrings/description/

Given a string s, return the number of palindromic substrings in it.

A string is a palindrome when it reads the same backward as forward.

A substring is a contiguous sequence of characters within the string.



Example 1:

Input: s = "abc"
Output: 3
Explanation: Three palindromic strings: "a", "b", "c".
Example 2:

Input: s = "aaa"
Output: 6
Explanation: Six palindromic strings: "a", "a", "a", "aa", "aa", "aaa".


Constraints:

1 <= s.length <= 1000
s consists of lowercase English letters.

"""

def palindromic_substrings(s: str) -> List[List[int]]:
    n = len(s)
    dp = [[int(i == j) for j in range(n)] for i in range(n)]

    for d in range(2, n + 1):
        for i in range(n - d + 1):
            j = i + d - 1
            dp[i][j] = int(
                s[i] == s[j] and
                (
                        d == 2 or
                        dp[i + 1][j - 1]
                )
            )

    return dp


def count_palindromes(s: str) -> int:
    return sum(sum(row) for row in palindromic_substrings(s))

"""

516. Longest Palindromic Subsequence
Solved
Medium

https://leetcode.com/problems/longest-palindromic-subsequence/description/

Given a string s, find the longest palindromic subsequence's length in s.

A subsequence is a sequence that can be derived from another sequence by deleting some or no elements without changing the order of the remaining elements.



Example 1:

Input: s = "bbbab"
Output: 4
Explanation: One possible longest palindromic subsequence is "bbbb".
Example 2:

Input: s = "cbbd"
Output: 2
Explanation: One possible longest palindromic subsequence is "bb".


Constraints:

1 <= s.length <= 1000
s consists only of lowercase English letters.

"""


def longest_palindromic_subsequence(s: str) -> int:
    n, best = len(s), 1
    dp = [[int(i == j) for j in range(n)] for i in range(n)]

    for d in range(2, n + 1):
        for i in range(n - d + 1):
            j = i + d - 1
            dp[i][j] = (
                (2 + (
                    0 if d == 2
                    else
                    dp[i + 1][j - 1]
                )) if s[i] == s[j]
                else
                max(dp[i + 1][j], dp[i][j - 1])
            )
            best = max(best, dp[i][j])

    return best

"""

1143. Longest Common Subsequence
Solved
Medium

https://leetcode.com/problems/longest-common-subsequence/description/

Given two strings text1 and text2, return the length of their longest common subsequence. If there is no common subsequence, return 0.

A subsequence of a string is a new string generated from the original string with some characters (can be none) deleted without changing the relative order of the remaining characters.

For example, "ace" is a subsequence of "abcde".
A common subsequence of two strings is a subsequence that is common to both strings.



Example 1:

Input: text1 = "abcde", text2 = "ace" 
Output: 3  
Explanation: The longest common subsequence is "ace" and its length is 3.
Example 2:

Input: text1 = "abc", text2 = "abc"
Output: 3
Explanation: The longest common subsequence is "abc" and its length is 3.
Example 3:

Input: text1 = "abc", text2 = "def"
Output: 0
Explanation: There is no such common subsequence, so the result is 0.


Constraints:

1 <= text1.length, text2.length <= 1000
text1 and text2 consist of only lowercase English characters.

"""

def longest_common_subsequence(s: str, t: str) -> int:
    m, n = len(s), len(t)
    dp = [[0 for _ in range(n + 1)] for _ in range(m + 1)]

    for i in reversed(range(m)):
        for j in reversed(range(n)):
            dp[i][j] = (
                1 + (dp[i + 1][j + 1])
                if s[i] == t[j] else
                max(
                    dp[i + 1][j],
                    dp[i][j + 1]
                )
            )

    return dp[0][0]

"""

72. Edit Distance
Solved
Medium

https://leetcode.com/problems/edit-distance/description/

Given two strings word1 and word2, return the minimum number of operations required to convert word1 to word2.

You have the following three operations permitted on a word:

Insert a character
Delete a character
Replace a character

Example 1:

Input: word1 = "horse", word2 = "ros"
Output: 3
Explanation: 
horse -> rorse (replace 'h' with 'r')
rorse -> rose (remove 'r')
rose -> ros (remove 'e')
Example 2:

Input: word1 = "intention", word2 = "execution"
Output: 5
Explanation: 
intention -> inention (remove 't')
inention -> enention (replace 'i' with 'e')
enention -> exention (replace 'n' with 'x')
exention -> exection (replace 'n' with 'c')
exection -> execution (insert 'u')

Constraints:

0 <= word1.length, word2.length <= 500
word1 and word2 consist of lowercase English letters.

"""

def edit_distance(s: str, t: str) -> int:
    m, n = len(s), len(t)
    dp = [[float('inf') for _ in range(n + 1)] for _ in range(m + 1)]

    for i in range(m + 1):
        dp[i][n] = m - i

    for j in range(n + 1):
        dp[m][j] = n - j

    for i in reversed(range(m)):
        for j in reversed(range(n)):
            dp[i][j] = min(
                dp[i + 1][j + 1] + (0 if s[i] == t[j] else 1),
                1 + dp[i + 1][j],
                1 + dp[i][j + 1]
            )

    return dp[0][0]

"""

300. Longest Increasing Subsequence
Solved
Medium

https://leetcode.com/problems/longest-increasing-subsequence/

Given an integer array nums, return the length of the longest strictly increasing subsequence.

Example 1:

Input: nums = [10,9,2,5,3,7,101,18]
Output: 4
Explanation: The longest increasing subsequence is [2,3,7,101], therefore the length is 4.
Example 2:

Input: nums = [0,1,0,3,2,3]
Output: 4
Example 3:

Input: nums = [7,7,7,7,7,7,7]
Output: 1

Constraints:

1 <= nums.length <= 2500
-104 <= nums[i] <= 104

Follow up: Can you come up with an algorithm that runs in O(n log(n)) time complexity?

"""

def longest_increasing_subsequence(vs: List[int]) -> int:
    n = len(vs)
    dp = [1] * n

    for i in reversed(range(n - 1)):
        dp[i] = 1 + max(
            [dp[j] for j in range(i, n) if vs[i] < vs[j]], default=0
        )

    return max(dp)