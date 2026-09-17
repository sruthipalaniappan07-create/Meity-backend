class User:

    def __init__(self):
        self.name = "Sruthi"
        self.age = 19

    def show(self):
        print("Name =", self.name)
        print("Age =", self.age)


user = User()

user.show()