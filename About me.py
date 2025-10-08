class Rain:
    def __init__(self, name, age, hobby, dream, ethnicity):
        self.name = name
        self.age = age
        self.hobby = hobby
        self.dream = dream
        self.ethnicity = ethnicity

    def study(self):
        print(f"{self.name} is studying Compsci at Binus. ⚙️")

    def tune_car(self):
        print(f"{self.name} is tuning his BMW F30 to push more power! 🚗💨")

    def relax(self):
        print(f"{self.name} is reading while listening to songs. 🎧")

    def goal(self):
        print(f"{self.name}'s dream is to chill and enjoy life! 🔧")

    def show_ethnicity(self):
        print(f"{self.name} is {self.ethnicity}!")

rain = Rain("Adisetyo", 19, "Car tuning", "Have a chill life", "Jawa")

rain.study()
rain.tune_car()
rain.relax()
rain.goal()
rain.show_ethnicity()
