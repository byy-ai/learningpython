def Student_parameters():
    name = input("Enter your name: ")
    age = input("Enter your age: ")
    course = input("Enter your course: ")
    stud_id = input("Enter your student id: ")
    return name, age, course, stud_id


def student_scores():
    score1 = int(input("Enter your first score: "))
    score2 = int(input("Enter your second score: "))
    score3 = int(input("Enter your third score: "))
    score4 = int(input("Enter your fourth score: "))
    score5 = int(input("Enter your fifth score: "))
    return score1, score2, score3, score4, score5


def total_score(score1, score2, score3, score4, score5):
    numbers = [score1, score2, score3, score4, score5]
    total = sum(numbers)
    print("Total score is", total)
    return total


def average_score(score1, score2, score3, score4, score5):
    numbers = [score1, score2, score3, score4, score5]
    average = sum(numbers) / len(numbers)
    print("Average score is", average)
    return average


def calculate_grade(average):
    if average >= 90:
        grade = "A"
    elif average >= 80:
        grade = "B"
    elif average >= 70:
        grade = "C"
    elif average >= 60:
        grade = "D"
    else:
        grade = "F"
    print("Grade is", grade)
    return grade


def main():
    name, age, course, stud_id = Student_parameters()
    score1, score2, score3, score4, score5 = student_scores()

    total = total_score(score1, score2, score3, score4, score5)
    average = average_score(score1, score2, score3, score4, score5)
    grade = calculate_grade(average)

    print("Student Name:", name)
    print("Age:", age)
    print("Course:", course)
    print("Student ID:", stud_id)
    print("Final Grade:", grade)


if __name__ == "__main__":
    main()

