from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QLabel,
    QFrame,
)


class Dashboard(QWidget):

    def __init__(self):
        super().__init__()

        self.setup_ui()

    def setup_ui(self):

        # Main dashboard layout
        main_layout = QVBoxLayout(self)
        main_layout.setSpacing(20)

        # Dashboard title
        title = QLabel("Hotel Overview")
        title.setStyleSheet("""
            font-size: 24px;
            font-weight: bold;
            color: #1e293b;
        """)

        subtitle = QLabel("Here's what's happening at your hotel today.")
        subtitle.setStyleSheet("""
            font-size: 13px;
            color: #64748b;
        """)

        main_layout.addWidget(title)
        main_layout.addWidget(subtitle)

        # Statistics cards
        cards_layout = QGridLayout()
        cards_layout.setSpacing(15)

        cards = [
            ("Total Rooms", "40", "#2563eb"),
            ("Available Rooms", "25", "#16a34a"),
            ("Occupied Rooms", "15", "#ea580c"),
            ("Today's Revenue", "Rp 2.500.000", "#7c3aed"),
        ]

        for index, (name, value, color) in enumerate(cards):

            card = QFrame()
            card.setStyleSheet("""
                QFrame {
                    background-color: white;
                    border: 1px solid #e2e8f0;
                    border-radius: 10px;
                }
            """)

            card_layout = QVBoxLayout(card)
            card_layout.setContentsMargins(18, 18, 18, 18)

            name_label = QLabel(name)
            name_label.setStyleSheet("""
                color: #64748b;
                font-size: 13px;
                border: none;
            """)

            value_label = QLabel(value)
            value_label.setStyleSheet(f"""
                color: {color};
                font-size: 22px;
                font-weight: bold;
                border: none;
            """)

            card_layout.addWidget(name_label)
            card_layout.addWidget(value_label)

            cards_layout.addWidget(
                card,
                index // 2,
                index % 2
            )

        main_layout.addLayout(cards_layout)

        # Room overview
        room_title = QLabel("Room Overview")
        room_title.setStyleSheet("""
            font-size: 18px;
            font-weight: bold;
            color: #1e293b;
        """)

        main_layout.addWidget(room_title)

        room_info = QLabel(
            "Room status information will appear here."
        )

        room_info.setStyleSheet("""
            background-color: white;
            border: 1px solid #e2e8f0;
            border-radius: 10px;
            padding: 25px;
            color: #64748b;
        """)

        main_layout.addWidget(room_info)

        # Push content toward the top
        main_layout.addStretch()