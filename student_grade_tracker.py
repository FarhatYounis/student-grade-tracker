def calculate_average(grades):
    return sum(grades) / len(grades)


def highest_grade(grades):
    return max(grades)


def lowest_grade(grades):
    return min(grades)


def main():
    print("Student Grade Tracker")

    grades = []

    try:
        num_grades = int(input("How many grades would you like to enter? "))

        if num_grades <= 0:
            print("Please enter at least 1 grade.")
            return

        for i in range(num_grades):
            grade = float(input(f"Enter grade {i + 1}: "))
            if grade < 0 or grade > 100:
                print("Grade must be between 0 and 100.")
                return
            grades.append(grade)

        average = calculate_average(grades)
        highest = highest_grade(grades)
        lowest = lowest_grade(grades)

        print("\nGrade Summary")
        print("Grades entered:", grades)
        print("Average grade:", round(average, 2))
        print("Highest grade:", highest)
        print("Lowest grade:", lowest)

        if average >= 70:
            print("Overall performance: Strong")
        elif average >= 50:
            print("Overall performance: Satisfactory")
        else:
            print("Overall performance: Needs Improvement")

    except ValueError:
        print("Error: Please enter valid numeric values.")


if __name__ == "__main__":
    main()