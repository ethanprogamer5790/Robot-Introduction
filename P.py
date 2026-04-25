class Parrot:

    # class attribute
    species = "Robot"

    # Instance attribute
    def __init__(self, name, age):
        self.name = name
        self.age = age

# instantiate the parrot class
blu = Parrot("AI", 2026)

# acces the class attributes
print("AI is a {}".format(blu.species))

# access the instance attributes
print("{} was made in {} ".format( blu.name, blu.age))
