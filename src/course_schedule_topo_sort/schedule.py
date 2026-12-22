"""Determining whether all of a set of courses can be completed
given a list of prerequisite pairs, built from scratch via Kahn's
algorithm for topological sorting - a cycle in the prerequisite
graph is exactly what makes a schedule impossible, and Kahn's
algorithm detects a cycle naturally: whatever courses are left
over after every course with no remaining prerequisites has been
"taken" must belong to one."""

from __future__ import annotations

from collections import deque

__all__ = ["can_finish_all_courses", "find_valid_course_order"]


def _build_graph(
    num_courses: int, prerequisites: list[tuple[int, int]]
) -> tuple[list[list[int]], list[int]]:
    adjacency: list[list[int]] = [[] for _ in range(num_courses)]
    in_degree = [0] * num_courses

    for course, prerequisite in prerequisites:
        adjacency[prerequisite].append(course)
        in_degree[course] += 1

    return adjacency, in_degree


def find_valid_course_order(
    num_courses: int, prerequisites: list[tuple[int, int]]
) -> list[int] | None:
    """Returns a valid order to take all `num_courses` courses
    (numbered `0` to `num_courses - 1`) respecting every
    `(course, prerequisite)` pair in `prerequisites`, or `None` if
    no valid order exists (the prerequisites contain a cycle).

    Every course with zero remaining prerequisites is queued up
    first. Each time a course is taken (dequeued and appended to
    the result), every course that depended on it has its
    remaining-prerequisite count decremented; any course whose
    count reaches zero as a result becomes available and is
    queued. If, once the queue empties, not every course has been
    taken, the untaken courses form a cycle among themselves -
    each one's remaining prerequisites depend, directly or
    indirectly, on another untaken course, so none of them could
    ever reach zero.
    """
    adjacency, in_degree = _build_graph(num_courses, prerequisites)

    queue = deque(
        course for course in range(num_courses) if in_degree[course] == 0
    )
    order: list[int] = []

    while queue:
        course = queue.popleft()
        order.append(course)

        for dependent in adjacency[course]:
            in_degree[dependent] -= 1
            if in_degree[dependent] == 0:
                queue.append(dependent)

    if len(order) != num_courses:
        return None

    return order


def can_finish_all_courses(
    num_courses: int, prerequisites: list[tuple[int, int]]
) -> bool:
    """Returns whether all `num_courses` courses can be completed
    given `prerequisites`, i.e. whether `find_valid_course_order`
    finds a valid order at all."""
    return find_valid_course_order(num_courses, prerequisites) is not None
