class Battery:

    def __init__(self):
        self.voltage = 72
        self.capacity = 100

    def show(self):
        print("Voltage =", self.voltage)
        print("Capacity =", self.capacity)


battery = Battery()

battery.show()