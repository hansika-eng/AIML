# Smart student analyzer using functions

def predict_performance(study, attendance):
    if study > 7 and attendance > 85:
        return "Excellent"
    elif study > 5:
        return "Good"
    else:
        return "Average"

students = []

n = int(input("Enter number of students: "))

for i in range(n):
    name = input("Name: ")
    study = int(input("Study hours: "))
    attendance = int(input("Attendance: "))

    performance = predict_performance(study, attendance)
    students.append((name, performance))

print("\nResults:")
for s in students:
    print(s)