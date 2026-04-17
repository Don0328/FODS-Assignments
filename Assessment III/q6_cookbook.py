'''
Program: Cookbook using classes
'''

class Dish:
    def __init__(self, dish_id, name, ingredients, instructions):
        self.dish_id = dish_id
        self.name = name
        self.ingredients = ingredients
        self.instructions = instructions


class Cookbook:
    def __init__(self):
        self.dishes = []

    def add_dish(self, dish):
        self.dishes.append(dish)

    def show_dishes(self):
        for d in self.dishes:
            print("\nDish:", d.name)
            print("Ingredients:", d.ingredients)
            print("Instructions:", d.instructions)


# Example use
cookbook = Cookbook()

d1 = Dish(1, "Momo", "Flour, Meat", "Steam it")
cookbook.add_dish(d1)

cookbook.show_dishes()