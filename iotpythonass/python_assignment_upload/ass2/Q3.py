def student_result(name, marks):
    print("Student Name:", name)
    print("Marks:", marks)
    if marks >= 40:
        print("Result: Passed")
    else:
        print("Result: Failed")


if __name__ == "__main__":
    name = input("Enter student name: ")
    marks = float(input("Enter marks: "))

    print("\n--- Result ---")
    student_result(name, marks)
