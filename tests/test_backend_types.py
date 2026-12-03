"""The pinned backend types accept what the deployed backend sends.

Since backend #534 a submission can be graded by the official tests, and that
grading has no grader: ``graded_by_course_member_id`` is null. The types pinned
before that required a string, so the tutor failed to load the course content
of every auto-graded assignment, retried five times and gave up without an
answer (Lena on computor.at, 2026-12-03).
"""

from computor_types.student_course_contents import CourseContentStudentGet

TYPE = {
    "id": "type-1",
    "slug": "assignment",
    "color": "green",
    "course_id": "course-1",
    "course_content_kind_id": "assignment",
}


def _grading(n: int, grader):
    return {
        "id": f"grading-{n}",
        "submission_group_id": "group-1",
        "graded_by_course_member_id": grader,
        "grading": 1.0,
        "status": 1,
        "created_at": "2026-12-03T15:00:00Z",
    }


def test_course_content_with_gradings_from_the_official_tests():
    content = CourseContentStudentGet.model_validate({
        "id": "content-1",
        "path": "unit1.loops",
        "course_id": "course-1",
        "course_content_type_id": "type-1",
        "course_content_kind_id": "assignment",
        "position": 1.0,
        "course_content_type": TYPE,
        "result_count": 2,
        "submission_count": 2,
        "color": "green",
        "submission_group": {
            "id": "group-1",
            "gradings": [_grading(0, None), _grading(1, None), _grading(2, "tutor-1")],
        },
    })

    graders = [g.graded_by_course_member_id for g in content.submission_group.gradings]
    assert graders == [None, None, "tutor-1"]
