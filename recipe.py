class Recipe:
    """
    Store and display the information for one recipe.
    """

    CATEGORIES = ['Breakfast', 'Lunch', 'Dinner', 'Dessert', 'Snack', 'Drink', 'Other']
    DIFFICULTIES = ['Easy', 'Medium', 'Hard']

    def __init__(self, name, category, ingredients, instructions, prep_time, servings, difficulty, notes) -> None:
        """
        Validate and store the recipe information in private variables.
        """
        # These checks also protect recipes loaded from the CSV file.
        if name.strip() == '':
            raise ValueError('Please enter a recipe name')
        if category not in Recipe.CATEGORIES:
            raise ValueError('Please select a recipe category')
        if len(ingredients) == 0:
            raise ValueError('Please enter at least one ingredient')
        if len(instructions) == 0:
            raise ValueError('Please enter recipe instructions')
        if prep_time <= 0:
            raise ValueError('Prep time must be greater than 0')
        if servings <= 0:
            raise ValueError('Servings must be greater than 0')
        if difficulty not in Recipe.DIFFICULTIES:
            raise ValueError('Please select a recipe difficulty')

        self.__name = name.strip()
        self.__category = category
        self.__ingredients = ingredients[:]
        self.__instructions = instructions[:]
        self.__prep_time = prep_time
        self.__servings = servings
        self.__difficulty = difficulty
        self.__notes = notes.strip()

    def get_name(self) -> str:
        """Return the recipe name."""
        return self.__name

    def get_category(self) -> str:
        """Return the recipe category."""
        return self.__category

    def get_ingredients(self) -> list:
        """Return a copy of the ingredient list."""
        return self.__ingredients[:]

    def get_instructions(self) -> list:
        """Return a copy of the instruction list."""
        return self.__instructions[:]

    def get_prep_time(self) -> int:
        """Return the preparation time in minutes."""
        return self.__prep_time

    def get_servings(self) -> int:
        """Return the number of servings."""
        return self.__servings

    def get_difficulty(self) -> str:
        """Return the recipe difficulty."""
        return self.__difficulty

    def get_notes(self) -> str:
        """Return the optional recipe notes."""
        return self.__notes

    def __str__(self) -> str:
        """
        Format the recipe for the details panel.
        """
        result = f'{self.__name}\n\n'
        result += f'Category: {self.__category}\n'
        result += f'Prep time: {self.__prep_time} minutes\n'
        result += f'Servings: {self.__servings}\n'
        result += f'Difficulty: {self.__difficulty}\n\n'

        result += 'INGREDIENTS\n'
        for ingredient in self.__ingredients:
            result += f'- {ingredient}\n'

        result += '\nINSTRUCTIONS\n'
        step = 1
        for instruction in self.__instructions:
            result += f'{step}. {instruction}\n'
            step += 1

        result += '\nNOTES\n'
        if self.__notes == '':
            result += 'No notes'
        else:
            result += self.__notes

        return result
