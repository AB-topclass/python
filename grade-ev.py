def grade_evaluator():
    name = input("Enter your name: ")
    score = float(input("Enter your score (0-100): "))

    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"

    print(f"Student: {name}")
    print(f"Score: {score}")
    print(f"Grade: {grade}")

if __name__ == "__main__":
    grade_evaluator()

