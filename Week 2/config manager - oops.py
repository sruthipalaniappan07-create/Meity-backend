class Config:

    def __init__(self):
        self.voltage = 72
        self.temperature = 40

    def show(self):
        print("Voltage =", self.voltage)
        print("Temperature =", self.temperature)


config = Config()

config.show()