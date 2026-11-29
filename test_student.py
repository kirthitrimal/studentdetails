from student import student_details

def test_student_details():
    expected = (
        "------ STUDENT DETAILS ------\n"
        "Name: Rahul\n"
        "USN: 123\n"
        "College: ABC College\n"
        "City: Mysuru"
    )

    assert student_details(
        "Rahul",
        "123",
        "ABC College",
        "Mysuru"
    ) == expected