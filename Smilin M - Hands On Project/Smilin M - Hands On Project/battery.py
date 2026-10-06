import logging

# ------------------
# LOGGING SYSTEM
# ------------------

logging.basicConfig(
    filename="battery.log",
    level=logging.INFO
)

# ------------------
# USER MODEL
# ------------------

class User:

    def __init__(self, name):

        self.name = name

# ------------------
# CONFIG MANAGER
# ------------------

class Config:

    def __init__(self):

        self.settings = {}

    def add(self, key, value):

        self.settings[key] = value

    def show(self):

        for key, value in self.settings.items():

            print(key, ":", value)

# ------------------
# BATTERY MODEL
# ------------------

class Battery:

    def __init__(self, voltage, current):

        self.__voltage = voltage
        self.__current = current

    def power(self):

        return self.__voltage * self.__current

    def display(self):

        print("Voltage :", self.__voltage)

        print("Current :", self.__current)

        print("Power :", self.power())

# ------------------
# MAIN
# ------------------

user = User("Smilin")

print("\nUser :", user.name)

config = Config()

config.add("Threshold Voltage", 11)

config.add("Battery Capacity", 3000)

print("\nConfiguration")

config.show()

battery = Battery(12, 5)

print("\nBattery Status")

battery.display()

logging.info("Battery Monitoring Started")

logging.info(
    "Power Calculated = %s",
    battery.power()
)

print("\nData Logged Successfully")
