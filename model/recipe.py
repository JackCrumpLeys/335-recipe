from datetime import datetime
import model.catagory as catagory

class Recipe:
    def __init__(
        self,
        name: str,
        images: list[str],
        ingredients: list[str],
        author: str,
        date: int,
        rating: int,
        ingrediant_quantities: list[int],
        preparation_time: datetime,
        instructions: str,
        catagory: "catagory.Catagory",
        id: int,
        cook_time: int,
        recipe_yield: int,
        servings: int,
        description: str,
        reviews: list[int]
    ):
        self.__name = name
        self.__images = images
        self.__ingredients = ingredients
        self.__author = author
        self.__date = date
        self.__rating = rating
        self.__ingrediant_quantities = ingrediant_quantities
        self.__preparation_time = preparation_time
        self.__instructions = instructions
        self.__catagory = catagory
        self.__id = id
        self.__cook_time = cook_time
        self.__recipe_yield = recipe_yield
        self.__servings = servings
        self.__description = description
        self.__reviews = reviews
        

    def __repr__(self):
        return f"<Recipe: {self.name} by {self.author}, id: {self.id}>"
    @property
    def name(self) ->  str:
        return self.__name
    
    @property
    def images(self) ->  list[str]:
        return self.__images
    
    @property
    def ingredients(self) ->  list[str]:
        return self.__ingredients
    
    @property
    def author(self) ->  str:
        return self.__author
    
    @property
    def date(self) ->  int:
        return self.__date
    
    @property
    def rating(self) ->  int:
        return self.__rating
    
    @property
    def ingrediant_quantities(self) ->  list[int]:
        return self.__ingrediant_quantities
    
    @property
    def preparation_time(self) ->  int:
        return self.__preparation_time
    
    @property
    def instructions(self) ->  str:
        return self.__instructions
    
    @property
    def catagory(self) -> "catagory.Catagory":
        return self.__catagory
    
    @property
    def id(self) ->  int:
        return self.__id
    
    @property
    def cook_time(self) ->  int:
        return self.__cook_time
    
    @property
    def recipe_yield(self) ->  int:
        return self.__recipe_yield
    
    @property
    def servings(self) ->  int:
        return self.__servings
    
    @property
    def description(self) ->  str:
        return self.__description
    
    @property
    def reviews(self) ->  list[int]:
        return self.__reviews
        
