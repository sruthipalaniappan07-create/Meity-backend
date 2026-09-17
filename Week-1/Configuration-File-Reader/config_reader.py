config = {}

try:
    with open("config.txt", "r") as file:
        for line in file:
            line = line.strip()

            if line and "=" in line:
                key, value = line.split("=", 1)
                config[key.strip()] = value.strip()

    print("Configuration Settings:")

    for key, value in config.items():
        print(f"{key}: {value}")

except FileNotFoundError:
    print("Configuration file not found.")
