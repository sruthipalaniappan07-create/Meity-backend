import csv

log_counts = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

try:
    with open("logs.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            level = row["Level"].upper()

            if level in log_counts:
                log_counts[level] += 1

    print("Log Summary")
    print("-----------")

    for level, count in log_counts.items():
        print(f"{level}: {count}")

except FileNotFoundError:
    print("Log file not found.")
