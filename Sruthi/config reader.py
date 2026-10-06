def load_config(path):
    d = {}

    try:
        f = open(path, "r")

        for line in f:
            line = line.strip()

            if line == "":
                continue

            if line.startswith("#"):
                continue

            if "=" not in line:
                print("wrong line")
                continue

            p = line.split("=", 1)

            key = p[0]
            value = p[1]

            if key == "":
                print("empty key")
                continue

            value = convert_value(value)

            d[key] = value

        f.close()

    except FileNotFoundError:
        print("file not found")

    return d


def convert_value(value):

    if value.lower() == "true":
        return True

    if value.lower() == "false":
        return False

    try:
        return int(value)
    except:
        pass

    try:
        return float(value)
    except:
        return value


def get_value(config, key, default=None):
    return config.get(key, default)


def save_config(config, path):

    try:
        f = open(path, "w")

        for key in config:
            f.write(key + "=" + str(config[key]) + "\n")

        f.close()

        print("file saved")

    except:
        print("error")


if __name__ == "__main__":

    c = load_config("sample_config.txt")

    print(c)

    print(get_value(c, "name"))
    print(get_value(c, "age", 0))

    c["name"] = "Sruthi"

    save_config(c, "sample_config.txt")