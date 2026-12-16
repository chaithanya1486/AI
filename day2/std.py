
student = {}

n = int(input("Enter number of students: "))

# Taking student details
for i in range(n):
    name = input("Enter student name: ")

    marks = list(map(int, input("Enter marks of 3 subjects: ").split()))

    student[name] = marks


# 1. Display all students and their marks
print("\n--- Student Details ---")

for name, marks in student.items():
    print(name, ":", marks)


# 2. Calculate average of each student
print("\n--- Student Averages ---")

averages = {}

for name, marks in student.items():
    avg = sum(marks) / len(marks)
    averages[name] = avg
    print(name, "Average:", avg)


# 3. Find the topper
topper = max(averages, key=averages.get)

print("\nTopper:", topper)
print("Topper Average:", averages[topper])


# 4. Students scoring above 80
print("\n--- Students Above 80 ---")

for name, avg in averages.items():
    if avg > 80:
        print(name, ":", avg)


# 5. Remove duplicate marks using set
print("\n--- Unique Marks ---")

for name, marks in student.items():
    unique_marks = set(marks)
    print(name, ":", unique_marks)


# 6. List comprehension for averages
average_list = [sum(marks) / len(marks)
                for marks in student.values()]

print("\nAverage List:", average_list)
