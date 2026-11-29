import sys

def student_details(name, usn, college, city):
    return (
        "------ STUDENT DETAILS ------\n"
        "Name: " + name + "\n"
        "USN: " + usn + "\n"
        "College: " + college + "\n"
        "City: " + city
    )

if __name__ == "__main__":
    if len(sys.argv) == 5:
        result = student_details(
            sys.argv[1],
            sys.argv[2],
            sys.argv[3],
            sys.argv[4]
        )
        print(result)
    else:
        print("Please provide all required details")