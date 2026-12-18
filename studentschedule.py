schedule = {}

n = int(input("Enter number of subjects: "))

for i in range(n):
    subject = input("Enter subject name: ")
    hours = int(input("Enter study hours: "))
    schedule[subject] = hours

print("\n----- STUDY SCHEDULE -----")

for subject, hours in schedule.items():
    print(subject, ":", hours, "hours")

total = sum(schedule.values())

print("--------------------------")
print("Total Study Hours:", total)