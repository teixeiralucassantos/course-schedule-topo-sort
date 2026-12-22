# course-schedule-topo-sort

Determining whether all of a set of courses can be completed given
a list of prerequisite pairs, built entirely from scratch via
Kahn's algorithm for topological sorting.

## Decisions worth knowing

- **A cycle in the prerequisite graph is exactly what makes a
  schedule impossible** - if course A needs B, B needs C, and C
  needs A, none of the three can ever be taken first, so no valid
  order exists for any of them.
- **Kahn's algorithm detects a cycle naturally, without any
  separate cycle-detection pass**: every course with zero
  remaining prerequisites is queued and "taken" first; each time a
  course is taken, every course depending on it has its remaining-
  prerequisite count decremented, and any that reaches zero
  becomes newly available. Whatever courses are left over once the
  queue empties must belong to a cycle - each one's remaining
  prerequisites depend, directly or indirectly, on another untaken
  course, so none of them could ever reach zero on their own.
- **The same traversal that checks feasibility also produces a
  valid course order for free** - `find_valid_course_order` returns
  that order (or `None` on a cycle), and `can_finish_all_courses`
  is simply "did that function return something other than
  `None`".

## Usage

```python
from course_schedule_topo_sort import can_finish_all_courses, find_valid_course_order

can_finish_all_courses(2, [(1, 0)])        # True  (take 0, then 1)
can_finish_all_courses(2, [(1, 0), (0, 1)])  # False (a cycle)
find_valid_course_order(4, [(1, 0), (2, 0), (3, 1), (3, 2)])  # e.g. [0, 1, 2, 3]
```

## Tests

`pytest` (8 tests) plus an end-to-end demo: a university-degree-
planning scenario, a direct cycle, a diamond-shaped dependency
graph, a cycle hidden among otherwise-fine edges, and 150 random
graphs matched against an independent DFS-based cycle detector
(the classic white/gray/black coloring scheme).

- `test_many_random_graphs_agree_with_an_independent_cycle_detector`
  is the strongest available correctness check - confirming Kahn's
  algorithm agrees with DFS-based cycle detection on feasibility,
  and that every order it returns is a valid permutation respecting
  every prerequisite edge.

## Known limitations

- Prerequisite pairs are given as `(course, prerequisite)` tuples;
  a caller using the opposite convention would need to swap each
  pair before calling.
- Does not detect or reject a prerequisite pair referencing a
  course number outside `[0, num_courses)`; such input produces an
  `IndexError` rather than a dedicated validation error.
