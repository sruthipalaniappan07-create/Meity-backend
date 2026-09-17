import csv
import os

# ------------------
# CONFIG READER
# ------------------

config = {}

with open("config.txt", "r") as file:

    for line in file:

        key, value = line.strip().split("=")

        config[key] = value

print("\n----- CONFIGURATION -----")

for key, value in config.items():

    print(key, ":", value)

# ------------------
# CSV PARSER
# ------------------

print("\n----- STUDENTS -----")

students = []

with open("students.csv", "r") as file:

    reader = csv.DictReader(file)

    for row in reader:

        students.append(row)

        print(row["Name"], row["CGPA"])

# ------------------
# FILE MANAGEMENT
# ------------------

filename = "report.txt"

if os.path.exists(filename):

    print("\nReport file exists")

else:

    print("\nCreating report file")

    open(filename, "w").close()

# ------------------
# REPORT GENERATION
# ------------------

with open("report.txt", "w") as file:

    file.write("STUDENT REPORT\n")

    for student in students:

        file.write(
            student["Name"]
            + " "
            + student["CGPA"]
            + "\n"
        )

print("\nReport Generated")
