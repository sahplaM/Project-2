from PyQt6.QtWidgets import QMainWindow
from gui import Ui_MainWindow
from recipe import Recipe
from storage import CsvStorage


class Logic(QMainWindow, Ui_MainWindow):
    """
    Connect the recipe collection interface to the model and CSV file.
    """

    def __init__(self) -> None:
        """Set up the window, buttons and existing recipes."""
        super().__init__()
        self.setupUi(self)

        self.__storage = CsvStorage()

        # Connect GUI widgets to their methods.
        self.button_add.clicked.connect(self.add_recipe)
        self.button_clear_form.clicked.connect(self.clear_form)
        self.pushButton.clicked.connect(self.search_recipes)
        self.pushButton_2.clicked.connect(self.clear_search)
        self.input_search.returnPressed.connect(self.search_recipes)
        self.list_recipes.itemSelectionChanged.connect(self.view_recipe)

        # Load saved recipes or create the CSV if it is missing.
        self.__recipes = self.__storage.load_recipes()

        # Display the recipe collection.
        self.tabs_recipe.setCurrentIndex(0)
        self.display_recipes(self.__recipes)
        self.input_search.setFocus()


    def parse_entries(self, text, empty_message, format_message) -> list:
        """Convert hyphen-prefixed ingredients or instructions into a list."""
        # Normalize repeated spaces, tabs and newlines.
        text = ' '.join(text.split())
        if text == '':
            raise ValueError(empty_message)
        if text[0] != '-':
            raise ValueError(format_message)
        if '|' in text:
            raise ValueError('Do not use | in ingredients or instructions')

        # Remove the first hyphen, then split at space + hyphen.
        # Hyphens inside words (all-purpose) and numbers (10-15) stay intact.
        items = text[1:].split(' -')
        entries = []
        for item in items:
            item = item.strip()
            if item == '':
                raise ValueError(format_message)
            entries.append(item)

        return entries

    def add_recipe(self) -> None:
        """Validate the form, save a recipe and refresh the collection."""
        self.label_add_message.setText('')
        invalid_input = self.input_name

        try:
            # Validate recipe name.
            name = self.input_name.text().strip()

            if name == '':
                raise ValueError('Please enter a recipe name')

            # Check for duplicate recipe names.
            for recipe in self.__recipes:
                if recipe.get_name() == name:
                    raise ValueError('A recipe with this name already exists')

            # Validate category.
            invalid_input = self.combo_category
            category = self.combo_category.currentText()

            if self.combo_category.currentIndex() == 0:
                raise ValueError('Please select a recipe category')

            # Validate difficulty.
            invalid_input = self.combo_difficulty
            difficulty = self.combo_difficulty.currentText()

            if self.combo_difficulty.currentIndex() == 0:
                raise ValueError('Please select a recipe difficulty')

            # Validate preparation time.
            invalid_input = self.input_prep_time
            prep_text = self.input_prep_time.text().strip()

            if prep_text == '':
                raise ValueError('Please enter prep time')

            try:
                prep_time = int(prep_text)
            except ValueError:
                raise ValueError('Prep time must be a whole number')

            if prep_time <= 0:
                raise ValueError('Prep time must be greater than 0')

            # Validate number of servings.
            invalid_input = self.input_servings
            servings_text = self.input_servings.text().strip()

            if servings_text == '':
                raise ValueError('Please enter number of servings')

            try:
                servings = int(servings_text)
            except ValueError:
                raise ValueError('Servings must be a whole number')

            if servings <= 0:
                raise ValueError('Servings must be greater than 0')

            # Validate ingredients.
            invalid_input = self.input_ingredients
            ingredients = self.parse_entries(self.input_ingredients.toPlainText(), 'Please enter at least one ingredient', 'Begin each ingredient with a hyphen (-)')

            # Validate instructions.
            invalid_input = self.input_instructions
            instructions = self.parse_entries(self.input_instructions.toPlainText(), 'Please enter recipe instructions', 'Begin each instruction with a hyphen (-)')

            # Retrieve optional notes.
            notes = self.input_notes.toPlainText().strip()

            # Create the recipe object.
            recipe = Recipe(name, category, ingredients, instructions, prep_time, servings, difficulty, notes)

        except ValueError as error:
            self.label_add_message.setStyleSheet('color: red;')
            self.label_add_message.setText(str(error))
            invalid_input.setFocus()
            return

        # Save the recipe before updating the collection.
        self.__storage.save_recipe(recipe)

        self.__recipes.append(recipe)
        self.clear_form()
        self.input_search.clear()
        self.display_recipes(self.__recipes)

        # Show the newly added recipe in the Collection tab.
        self.tabs_recipe.setCurrentIndex(0)
        self.list_recipes.setCurrentRow(len(self.__recipes) - 1)
        self.label_collection_message.setStyleSheet('color: green;')
        self.label_collection_message.setText(f'Recipe added: {name}')

    def display_recipes(self, recipes) -> None:
        """Display the names of the supplied recipes in the list widget."""
        self.list_recipes.clear()
        self.output_recipe.clear()
        self.label_collection_message.setStyleSheet('')

        for recipe in recipes:
            self.list_recipes.addItem(recipe.get_name())

        if len(recipes) == 0:
            self.label_collection_message.setStyleSheet('color: red;')
            self.label_collection_message.setText('No recipes found')
        else:
            self.label_collection_message.setText(f'{len(recipes)} recipe(s) found')

    def view_recipe(self) -> None:
        """Display the full details of the selected recipe."""
        selected_item = self.list_recipes.currentItem()
        if selected_item is None:
            self.output_recipe.clear()
            return

        selected_name = selected_item.text()
        for recipe in self.__recipes:
            if recipe.get_name() == selected_name:
                self.output_recipe.setPlainText(str(recipe))
                return

    def search_recipes(self) -> None:
        """Display recipes whose names contain the search text."""
        search_text = self.input_search.text().strip().lower()
        matches = []

        # Search is case-insensitive; blank text matches every name.
        for recipe in self.__recipes:
            if search_text in recipe.get_name().lower():
                matches.append(recipe)

        self.display_recipes(matches)

    def clear_search(self) -> None:
        """Clear the search and display the entire collection."""
        self.input_search.clear()
        self.display_recipes(self.__recipes)
        self.input_search.setFocus()

    def clear_form(self) -> None:
        """Clear the recipe form and return the cursor to its first field."""
        self.input_name.clear()
        self.combo_category.setCurrentIndex(0)
        self.input_ingredients.clear()
        self.input_instructions.clear()
        self.input_prep_time.clear()
        self.input_servings.clear()
        self.combo_difficulty.setCurrentIndex(0)
        self.input_notes.clear()
        self.label_add_message.setText('')
        self.input_name.setFocus()
