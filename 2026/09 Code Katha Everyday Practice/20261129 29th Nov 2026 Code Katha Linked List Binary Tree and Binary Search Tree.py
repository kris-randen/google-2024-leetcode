"""

Code Katha 29th Nov 2026 Linked List Binary Tree and Binary Search Tree

"""


from __future__ import annotations
from collections import deque, defaultdict
from typing import Optional, Iterator, Iterable, List


"""

Linked List

"""


class Node:
    def __init__(
            self,
            val: int = 0,
            next: Optional[Node] = None
    ):
        self.val = val
        self.next = next

    def __iter__(self):
        node = self
        while node:
            next = node.next
            yield node
            node = next


def all_nodes(x: Optional[Node]) -> Iterator[Node]:
    return iter(x) if x else iter(())


def all_values(xs: Iterable[Node]) -> Iterator[int]:
    return (x.val for x in xs)


def detach_front(x: Node) -> tuple[Node, Optional[Node]]:
    rest = x.next
    x.next = None
    return x, rest


def attach_after(tail: Node, x: Node) -> Node:
    tail.next = x
    x.next = None
    return x


def trim_after(prev: Node) -> Optional[Node]:
    rest = prev.next
    prev.next = None
    return rest


def delete_after(prev: Node) -> Optional[Node]:
    target = prev.next
    if not target:
        return None

    prev.next = target.next
    target.next = None
    return target


def advance(x: Optional[Node], k: int) -> Optional[Node]:
    if not x or k <= 0:
        return x

    for _ in range(k):
        if not x: break
        x = x.next
    return x


def has_k_nodes(x: Optional[Node], k: int) -> bool:
    return k <= 0 or advance(x, k - 1) is not None


def right_middle(x: Optional[Node]) -> Optional[Node]:
    slow = fast = x
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow


def left_middle(x: Optional[Node]) -> Optional[Node]:
    if not x:
        return None

    slow, fast = x, x.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow


def split(x: Optional[Node]) -> tuple[Optional[Node], Optional[Node]]:
    if not (left := x):
        return None, None

    mid = left_middle(left)
    right = trim_after(mid)
    return left, right


def weave(a: Optional[Node], b: Optional[Node]) -> Optional[Node]:
    dummy = tail = Node()

    while a or b:
        if a:
            node, a = detach_front(a)
            tail = attach_after(tail, node)
        if b:
            node, b = detach_front(b)
            tail = attach_after(tail, node)

    return dummy.next


def merge(a: Optional[Node], b: Optional[Node]) -> Optional[Node]:
    dummy = tail = Node()

    while a and b:
        if a.val <= b.val:
            node, a = detach_front(a)
        else:
            node, b = detach_front(b)
        tail = attach_after(tail, node)

    tail.next = a or b
    return dummy.next


def sort_list(x: Optional[Node]) -> Optional[Node]:
    if not x or not x.next:
        return x

    left, right = split(x)
    return merge(
        sort_list(left),
        sort_list(right)
    )


def cycle_meet(x: Optional[Node]) -> Optional[Node]:
    if not x:
        return None

    slow = fast = x
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

        if slow is fast:
            return slow

    return None


def has_cycle(x: Optional[Node]) -> Optional[Node]:
    return cycle_meet(x) is not None


def cycle_start(x: Optional[Node]) -> Optional[Node]:
    meet = cycle_meet(x)
    if not meet:
        return None

    slow, fast = x, meet
    while slow is not fast:
        slow = slow.next
        fast = fast.next
    return slow


def remove_kth_from_end(x: Optional[Node], k: int) -> Optional[Node]:
    if not x or k <= 0 or not has_k_nodes(x, k):
        return x

    dummy = Node(0, x)
    slow = fast = dummy
    fast = advance(fast, k)

    while fast and fast.next:
        slow = slow.next
        fast = fast.next

    delete_after(slow)
    return dummy.next


def reverse(x: Optional[Node]) -> Optional[Node]:
    prev, curr = None, x
    while curr:
        next = curr.next
        curr.next = prev
        prev = curr
        curr = next
    return prev


def reverse_prefix(x: Optional[Node], k: int) -> tuple[Optional[Node], Optional[Node], Optional[Node]]:
    if not x or k <= 0:
        return None, None, x

    prev, tail, curr = None, x, x
    for _ in range(k):
        if not curr: break
        next = curr.next
        curr.next = prev
        prev = curr
        curr = next
    return prev, tail, curr


def reverse_between(x: Optional[Node], left: int, right: int) -> Optional[Node]:
    if not x or left >= right or left <= 0 or not has_k_nodes(x, left):
        return x

    dummy = Node(0, x)
    before = advance(dummy, left - 1)
    start = before.next
    length = right - left + 1

    if not has_k_nodes(start, length):
        return dummy.next

    rhead, rtail, after = reverse_prefix(start, length)
    before.next = rhead
    rtail.next = after
    return dummy.next


def reverse_in_k_groups(x: Optional[Node], k: int) -> Optional[Node]:
    if not x or k <= 1:
        return x

    dummy = Node(0, x)
    before = dummy
    start = before.next

    while has_k_nodes(start, k):
        rhead, rtail, after = reverse_prefix(start, k)

        before.next = rhead
        rtail.next = after

        before = rtail
        start = before.next

    return dummy.next


"""

Binary Tree

"""















































































