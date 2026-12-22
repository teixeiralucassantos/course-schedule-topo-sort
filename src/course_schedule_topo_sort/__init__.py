"""Course schedule feasibility via topological sort (Kahn's algorithm), built from scratch."""

from .schedule import can_finish_all_courses, find_valid_course_order

__version__ = "0.1.0"

__all__ = ["can_finish_all_courses", "find_valid_course_order"]
