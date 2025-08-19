import model.recipe as recipe

class Catagory:
    def __init__(
        self,
        name:str,
        id:int,
        recipes:list["recipe.Recipe"]
    ):
        self.__name = name
        self.__id = id
        self.__recipes = recipes

    def __repr__(self):
        return f"<catagory: {self.__name}, ID: {self.__id}>"

    def add(self, r: "recipe.Recipe"):
        self.__recipes.append(r)

    @property
    def name(self) -> str:
        return self.__name
        
    @property    
    def id(self) -> int:
        return self.__id
        
    @property
    def recipes(self) -> list["recipe.Recipe"]:
        return self.__recipes
    
