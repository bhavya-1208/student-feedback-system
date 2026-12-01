feedback_list = []

def submit_feedback():
    print("\n--- SUBMIT FEEDBACK ---")

    name = input("Enter Student Name: ")
    roll = input("Enter Roll Number: ")
    course = input("Enter Course: ")
    subject = input("Enter Subject: ")
    teacher = input("Enter Teacher Name: ")

    while True:
        try:
            rating = int(input("Enter Rating (1-5): "))
            if 1 <= rating <= 5:
                break
            print("Rating must be between 1 and 5.")
        except ValueError:
            print("Please enter a valid number.")

    comment = input("Enter Your Feedback: ")

    feedback = {
        "name": name,
        "roll": roll,
        "course": course,
        "subject": subject,
        "teacher": teacher,
        "rating": rating,
        "comment": comment
    }

    feedback_list.append(feedback)

    print("\nFeedback submitted successfully!")


def view_feedback():
    print("\n--- ALL STUDENT FEEDBACK ---")

    if not feedback_list:
        print("No feedback available.")
        return

    for i, f in enumerate(feedback_list, start=1):
        print("\nFeedback Number:", i)
        print("Name:", f["name"])
        print("Roll Number:", f["roll"])
        print("Course:", f["course"])
        print("Subject:", f["subject"])
        print("Teacher:", f["teacher"])
        print("Rating:", f["rating"], "/5")
        print("Comment:", f["comment"])


def show_average():
    if not feedback_list:
        print("\nNo ratings available.")
        return

    total = sum(f["rating"] for f in feedback_list)
    average = total / len(feedback_list)

    print("\nAverage Rating:", round(average, 2), "/5")


def main():
    while True:
        print("\n===== STUDENT FEEDBACK SYSTEM =====")
        print("1. Submit Feedback")
        print("2. View All Feedback")
        print("3. View Average Rating")
        print("4. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            submit_feedback()
        elif choice == "2":
            view_feedback()
        elif choice == "3":
            show_average()
        elif choice == "4":
            print("Thank you for using the system!")
            break
        else:
            print("Invalid choice. Try again.")


main()
