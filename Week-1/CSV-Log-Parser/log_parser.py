import csv

def read_logs(filename):
    with open(filename, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            print("Timestamp:", row["timestamp"])
            print("Level:", row["level"])
            print("Message:", row["message"])
            print()

read_logs("logs.csv")
