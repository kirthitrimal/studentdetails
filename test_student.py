
from student import student_details

def test_student_details():
    expected = (
        "----- STUDENT DETAILS -----\n"
        "Name: Rahul\n"
        "USN: 123\n"
        "College: ABC College\n"
        "City: Mysuru\n"
        "Email: rahul@gmail.com"
    )

    assert student_details(
        "Rahul",
        "123",
        "ABC College",
        "Mysuru",
        "rahul@gmail.com"
    ) == expected
