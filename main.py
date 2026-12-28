import sys

from PySide6.QtWidgets import QApplication

from database.database import initialize_database
from ui.main_window import MainWindow


# Initialize database
initialize_database()


# Start application
app = QApplication(sys.argv)

window = MainWindow()
window.show()

sys.exit(app.exec())