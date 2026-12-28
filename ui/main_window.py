from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QStackedWidget,
)

from ui.dashboard import Dashboard


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Hotel Management System")
        self.resize(1200, 750)

        self.setup_ui()

    def setup_ui(self):

        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Main horizontal layout
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Create sidebar
        sidebar = self.create_sidebar()

        # Create main content
        content = self.create_content()

        main_layout.addWidget(sidebar)
        main_layout.addWidget(content)

    def create_sidebar(self):

        sidebar = QWidget()
        sidebar.setFixedWidth(220)

        sidebar.setStyleSheet("""
            QWidget {
                background-color: #172554;
                color: white;
            }
        """)

        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(15, 25, 15, 20)
        layout.setSpacing(10)

        logo = QLabel("HOTEL MANAGER")
        logo.setStyleSheet("""
            font-size: 18px;
            font-weight: bold;
            color: white;
            padding: 10px;
        """)

        layout.addWidget(logo)

        navigation_items = [
            "Dashboard",
            "Rooms",
            "Reservations",
            "Guests",
            "Payments",
            "Maintenance",
            "Reports",
        ]

        for item in navigation_items:

            button = QPushButton(item)

            button.setStyleSheet("""
                QPushButton {
                    color: white;
                    background-color: transparent;
                    border: none;
                    text-align: left;
                    padding: 12px;
                    font-size: 14px;
                    border-radius: 6px;
                }

                QPushButton:hover {
                    background-color: #1e40af;
                }
            """)

            button.clicked.connect(
                lambda checked=False, name=item: self.show_page(name)
            )

            layout.addWidget(button)

        layout.addStretch()

        footer = QLabel("Hotel Management v1.0")
        footer.setStyleSheet("""
            color: #94a3b8;
            font-size: 11px;
            padding: 10px;
        """)

        layout.addWidget(footer)

        return sidebar

    def create_content(self):

        content = QWidget()

        layout = QVBoxLayout(content)
        layout.setContentsMargins(25, 20, 25, 25)
        layout.setSpacing(20)

        header = QHBoxLayout()

        self.page_title = QLabel("Dashboard")
        self.page_title.setStyleSheet("""
            font-size: 22px;
            font-weight: bold;
            color: #0f172a;
        """)

        header.addWidget(self.page_title)
        header.addStretch()

        layout.addLayout(header)

        self.pages = QStackedWidget()
        self.page_indices = {}

        # Dashboard
        dashboard = Dashboard()

        self.page_indices["Dashboard"] = self.pages.addWidget(
            dashboard
        )

        # Temporary placeholder pages
        for name in [
            "Rooms",
            "Reservations",
            "Guests",
            "Payments",
            "Maintenance",
            "Reports",
        ]:

            page = QWidget()
            page_layout = QVBoxLayout(page)

            message = QLabel(
                f"{name} management will be developed later."
            )

            message.setStyleSheet("""
                font-size: 16px;
                color: #64748b;
            """)

            page_layout.addWidget(message)

            self.page_indices[name] = self.pages.addWidget(page)

        layout.addWidget(self.pages)

        return content

    def show_page(self, name):

        index = self.page_indices[name]

        self.pages.setCurrentIndex(index)
        self.page_title.setText(name)