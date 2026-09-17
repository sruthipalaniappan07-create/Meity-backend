def read_config(filename):
    config = {}

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            if line and "=" in line:
                key, value = line.split("=", 1)
                config[key.strip()] = value.strip()

    return config


config = read_config("config.txt")

for key, value in config.items():
    print(key, ":", value)
