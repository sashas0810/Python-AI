import csv 
students = [
    {"Roll no": "101", "Name": "Anitha", "Department":"CSE", "Marks":80},
    {"Roll no": "102", "Name": "Sasha", "Department":"CSE", "Marks":99},
    {"Roll no": "103", "Name": "Nandita", "Department":"ECE", "Marks":88}
]
course = ("Python", 4)
print("Course Tuple: ", course)

with open ("students.txt", "w") as file:
    for student in students:
        file.write(str(student)+ "\n")

with open("students.csv", "w", newline= "") as file:
    fields = ["Roll no","Name", "Department", "Marks"]
    writer = csv.DictWriter(file, fieldnames = fields)
    writer.writeheader()
    writer.writerows(students)

print("\n-----Records from CSV-----")
with open ("students.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row["Roll no"], row["Name"], 
              row["Department"], row["Marks"])
