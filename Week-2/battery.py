class Battery:
    def __init__(self, voltage, current, temperature):
        self.voltage = voltage
        self.current = current
        self.temperature = temperature

    def get_power(self):
        return self.voltage * self.current

    def display(self):
        print("Voltage:", self.voltage, "V")
        print("Current:", self.current, "A")
        print("Temperature:", self.temperature, "°C")
        print("Power:", self.get_power(), "W")


battery = Battery(48, 10, 30)
battery.display()
