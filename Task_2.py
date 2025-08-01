class Human:
    species = "Homosapiens"

    def __init__(self, name):
        self.name = name

    def welcome(self):
        print(f"Welcome, {self.name}!")

    @classmethod
    def get_species(cls):
        return f"Species: {cls.species}"

    @staticmethod
    def info():
        return "Humans are the most intelligent species on Earth."

# Приклад використання
person = Human("Alice")
person.welcome()
print(Human.get_species())
print(Human.info())
