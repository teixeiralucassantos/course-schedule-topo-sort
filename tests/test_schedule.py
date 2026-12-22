import random

from course_schedule_topo_sort import can_finish_all_courses, find_valid_course_order


def _has_cycle_via_dfs(num_courses, prerequisites):
    adjacency = [[] for _ in range(num_courses)]
    for course, prerequisite in prerequisites:
        adjacency[prerequisite].append(course)

    WHITE, GRAY, BLACK = 0, 1, 2
    color = [WHITE] * num_courses
    found_cycle = [False]

    def visit(node):
        color[node] = GRAY
        for neighbor in adjacency[node]:
            if color[neighbor] == GRAY:
                found_cycle[0] = True
            elif color[neighbor] == WHITE:
                visit(neighbor)
        color[node] = BLACK

    for node in range(num_courses):
        if color[node] == WHITE:
            visit(node)

    return found_cycle[0]


class TestCanFinishAllCourses:
    def test_a_simple_linear_dependency(self):
        assert can_finish_all_courses(2, [(1, 0)]) is True

    def test_a_direct_cycle_of_two_courses(self):
        assert can_finish_all_courses(2, [(1, 0), (0, 1)]) is False

    def test_a_diamond_shaped_dependency_graph(self):
        assert can_finish_all_courses(4, [(1, 0), (2, 0), (3, 1), (3, 2)]) is True

    def test_no_prerequisites_at_all(self):
        assert can_finish_all_courses(1, []) is True

    def test_a_three_course_cycle(self):
        assert can_finish_all_courses(3, [(0, 1), (1, 2), (2, 0)]) is False


class TestFindValidCourseOrder:
    def test_a_cyclic_graph_returns_none(self):
        assert find_valid_course_order(2, [(1, 0), (0, 1)]) is None

    def test_the_returned_order_respects_every_prerequisite(self):
        """The core correctness property for a feasible graph: in
        the returned order, every prerequisite must come before
        the course that depends on it."""
        order = find_valid_course_order(4, [(1, 0), (2, 0), (3, 1), (3, 2)])
        assert order is not None
        position = {course: index for index, course in enumerate(order)}
        assert position[0] < position[1]
        assert position[0] < position[2]
        assert position[1] < position[3]
        assert position[2] < position[3]


class TestRandomStressAgainstDfsCycleDetection:
    def test_many_random_graphs_agree_with_an_independent_cycle_detector(self):
        """The core correctness property across many random
        graphs: Kahn's algorithm must report infeasible exactly
        when an independent DFS-based cycle detector (using the
        classic white/gray/black coloring) finds a cycle, and
        whenever it reports feasible, the returned order must be a
        permutation of every course that respects every
        prerequisite edge."""
        rng = random.Random(1)
        for _ in range(150):
            num_courses = rng.randint(1, 8)
            edges = []
            for _ in range(rng.randint(0, num_courses * 2)):
                a, b = rng.randint(0, num_courses - 1), rng.randint(0, num_courses - 1)
                if a != b:
                    edges.append((a, b))

            order = find_valid_course_order(num_courses, edges)

            if order is not None:
                assert sorted(order) == list(range(num_courses))
                position = {course: index for index, course in enumerate(order)}
                for course, prerequisite in edges:
                    assert position[prerequisite] < position[course]
            else:
                assert _has_cycle_via_dfs(num_courses, edges)
