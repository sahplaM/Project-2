import csv
from recipe import Recipe


class CsvStorage:
    """Load and save recipes using a CSV file."""

    def __init__(self) -> None:
        """Set the CSV filename and column headings."""
        self.__filename = 'recipes.csv'
        self.__headings = ['Name', 'Category', 'Ingredients', 'Instructions', 'Prep Time', 'Servings', 'Difficulty', 'Notes']

    def load_recipes(self) -> list:
        """Load saved recipes or initialize a missing or empty CSV file."""
        rows = []
        recipes = []

        try:
            input_file = open(self.__filename, 'r')
            reader = csv.reader(input_file)

            for row in reader:
                rows.append(row)

            input_file.close()

        except FileNotFoundError:
            rows = []

        # Create the file or add headings if it is empty.
        if len(rows) == 0:
            output_file = open(self.__filename, 'a', newline='')
            writer = csv.writer(output_file)
            writer.writerow(self.__headings)
            output_file.close()

        # Skip the headings and rebuild each recipe.
        for row in rows[1:]:
            name = row[0]
            category = row[1]
            ingredients = row[2].split('|')
            instructions = row[3].split('|')
            prep_time = int(row[4])
            servings = int(row[5])
            difficulty = row[6]
            notes = row[7]

            recipe = Recipe(name, category, ingredients, instructions, prep_time, servings, difficulty, notes)
            recipes.append(recipe)

        return recipes

    def save_recipe(self, recipe) -> None:
        """Append one recipe to the CSV file initialized at startup."""
        output_file = open(self.__filename, 'a', newline='')
        writer = csv.writer(output_file)

        # Combine each list into one CSV field.
        ingredients = '|'.join(recipe.get_ingredients())
        instructions = '|'.join(recipe.get_instructions())

        writer.writerow([recipe.get_name(), recipe.get_category(), ingredients, instructions, recipe.get_prep_time(), recipe.get_servings(), recipe.get_difficulty(), recipe.get_notes()])
        output_file.close()
