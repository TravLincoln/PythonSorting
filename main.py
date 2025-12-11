# SORTING IN PYTHON .sort() or sorted()
# Lists[], Tuples(), Dictionaries{"": ""}, Objects

# ------------- LISTS -------------
fruits = ["banana", "orange", "apple", "coconut"]

# arrange elements in alphabetical order / ascending order for numbers
# fruits.sort(reverse=True)
# print(fruits)

# ------------- TUPLES -------------

fruits = ("banana", "orange", "apple", "coconut")

# take tuple, sort it, then convert it into a tuple
# fruits = tuple(sorted(fruits, reverse=True))
# print(fruits)

# ------------- DICTIONARIES -------------

fruits = {"banana": 105,
          "orange": 73,
          "apple": 72,
          "coconut": 354}

# each key will have its value with .items() while being type casted to a dictionary

# Sort a dictionary by keys
# fruits = dict(sorted(fruits.items(), key=lambda item: item[0], reverse=True))

# Sort a dictionary by values
# fruits = dict(sorted(fruits.items(), key= lambda item: item[1]))

# Sort in reverse
# fruits = dict(sorted(fruits.items(), key= lambda item: item[1]))


# print(fruits)

# ------------- OBJECTS -------------

class Fruit:
    def __init__(self, name, calories):
        self.name = name
        self.calories = calories

    def __repr__(self):
        return f"{self.name}: {self.calories}"

fruits = [Fruit("banana", 105),
          Fruit("apple", 72),
          Fruit("orange", 73),
          Fruit("coconut", 354)]

#fruits = sorted(fruits, key= lambda fruit: fruit.name)
# reversed
# fruits = sorted(fruits, key= lambda fruit: fruit.name, reverse=True)

# sort by the fruits calories
#fruits = sorted(fruits, key= lambda fruit: fruit.calories)

# sort by the fruits calories reversed
fruits = sorted(fruits, key= lambda fruit: fruit.calories, reverse=True)


print(fruits)

