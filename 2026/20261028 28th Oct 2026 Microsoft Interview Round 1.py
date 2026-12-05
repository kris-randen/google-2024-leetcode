"""

Question 1

Given a list of time intervals, merge all overlapping intervals and return the result sorted by start time. Intervals that touch should also merge.

Input:  [(1, 4), (7, 9), (2, 5), (9, 12)]
Output: [(1, 5), (7, 12)]
Requirements:

Each interval has a start and end, with start < end.
The input may be unsorted or empty.
Do not modify the input.
Use your preferred programming

Test cases

Input:  [(1, 4), (2, 5), (7, 9), (9, 12)]
Output: [(1, 5), (7, 12)]

reach = float('-inf')
start = 1
end = 4

s, e = start, end


"""

from __future__ import annotations
from typing import List


def merge_2(us: List[tuple[int, int]], vs: List[tuple[int, int]]) -> List[tuple[int, int]]:

    pass





def merge_k(list_ints: List[List[tuple[int, int]]]) -> List[tuple[int, int]]:
    ints_0 = list_ints[0]

    for ints in list_ints[1:]:
        ints_0 = merge_2(ints_0, ints)

    return ints_0


def combine(ints: List[tuple[int, int]]) -> List[tuple[int, int]]:
    ints.sort(key=lambda x: x[0])
    s, e = ints[0]
    result = []

    for start, end in ints[1:]:
        if start <= e:
            e = max(e, end)
        else:
            result.append((s, e))
            s = start
            e = end
    result.append((s, e))
    return result





"""
Input:  [(1, 4), (2, 5), (7, 9), (9, 12)]
Output: [(1, 5), (7, 12)]

reach = float('-inf')
start = 1
end = 4

s, e = 1, 4

start = 2
end = 5
result = []

1
s = 1
e = 5
result []

2
start = 7
end = 9

result = [(1, 5)]
s = 7
e = 9


3
start = 9
end = 12

s = 9
e = 12
result = [(1, 5)]


"""


if __name__ == '__main__':
    us = [(1, 4), (2, 5), (7, 9), (9, 12)]
    print(combine(us))
