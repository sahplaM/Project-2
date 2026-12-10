from PyQt6.QtWidgets import QApplication
from logic import Logic


def main() -> None:
    """
    Start the Recipe Collection Manager.
    """
    application = QApplication([])
    window = Logic()
    window.show()
    application.exec()


if __name__ == '__main__':
    main()
