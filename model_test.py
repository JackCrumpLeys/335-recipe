from model.catagory import Catagory
from model.recipe import Recipe
from datetime import datetime



# First, create some categories. Note that the 'recipes' list is initially empty.
dessert_catagory = Catagory("Desserts", 101, [])
main_course_catagory = Catagory("Main Courses", 102, [])

# Now, create some recipes and assign them to the categories.
chocolate_cake = Recipe(
    "Classic Chocolate Cake",
    ["/images/choco_cake_1.jpg", "/images/choco_cake_2.jpg"],
    ["Flour", "Sugar", "Cocoa Powder", "Baking Soda", "Salt", "Egg", "Milk", "Vegetable Oil", "Vanilla Extract"],
    "Jane Doe",
    int(datetime(2023, 10, 26).timestamp()),
    5,
    [2, 2, 3, 4, 1, 2, 1, 1, 2],
    20, # in minutes
    "1. Preheat oven to 350 degrees F (175 degrees C)...",
    dessert_catagory,
    1,
    35, # in minutes
    12,
    12,
    "A rich and moist chocolate cake, perfect for any occasion.",
    [5, 4, 5, 5]
)

spaghetti_bolognese = Recipe(
    "Spaghetti Bolognese",
    ["/images/spaghetti_1.jpg"],
    ["Spaghetti", "Ground Beef", "Onion", "Garlic", "Crushed Tomatoes", "Tomato Paste", "Red Wine", "Beef Broth"],
    "John Smith",
    int(datetime(2024, 1, 15).timestamp()),
    4,
    [1, 1, 1, 2, 28, 6, 1, 2, 1],
    15,
    "1. Cook the spaghetti according to package directions...",
    main_course_catagory,
    2,
    90,
    6,
    6,
    "A classic and hearty Italian pasta dish.",
    [4, 4, 5, 3, 4]
)

apple_pie = Recipe(
    "Grandma's Apple Pie",
    ["/images/apple_pie_1.jpg", "/images/apple_pie_2.jpg"],
    ["Pie Crust", "Apples", "Sugar", "Flour", "Cinnamon", "Nutmeg", "Lemon Juice", "Butter"],
    "Jane Doe",
    int(datetime(2023, 11, 20).timestamp()),
    5,
    [2, 8, 3, 4, 1, 1, 2, 1, 2],
    30,
    "1. Preheat oven to 425 degrees F (220 degrees C)...",
    dessert_catagory,
    3,
    50,
    8,
    8,
    "A delicious and traditional apple pie, just like grandma used to make.",
    [5, 5, 5]
)

# Now, you can add the recipes to the 'recipes' list in their respective categories.
dessert_catagory.add(chocolate_cake)
dessert_catagory.add(apple_pie)
main_course_catagory.add(spaghetti_bolognese)

# You can now access the data like this:
print(dessert_catagory)
print(dessert_catagory.recipes)
print("\n")
print(main_course_catagory)
print(main_course_catagory.recipes)
print("\n")
print(chocolate_cake)
print(f"Ingredients for {chocolate_cake.name}: {chocolate_cake.ingredients}")

