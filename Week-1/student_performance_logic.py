# Student Performance Logic (ML Thinking)
study = int(input("Enter study hours: "))
attendance = int(input("Enter attendance %: "))
sleep = int(input("Enter sleep hours: "))
if study > 7 and attendance > 85 and sleep > 7:
    print("Excellent performance")
elif study > 5 and attendance > 70:
    print("Good performance")
else:
    print("Average or poor")