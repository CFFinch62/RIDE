from PyQt6.QtWidgets import (QWidget, QHBoxLayout, QLineEdit, QPushButton,
                            QCheckBox, QLabel, QFrame)
from PyQt6.QtGui import QIcon, QPixmap, QAction, QKeySequence
from PyQt6.QtCore import Qt, pyqtSignal
import re

class SearchWidget(QWidget):
    """
    A search widget that can be embedded in editors for find functionality.
    Similar to VS Code's search bar.
    """

    # Signals
    searchRequested = pyqtSignal(str, dict)  # search_text, options
    findNext = pyqtSignal()
    findPrevious = pyqtSignal()
    closeRequested = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
        self.setup_shortcuts()

    def setup_ui(self):
        """Set up the search widget UI."""
        self.setFixedHeight(40)
        self.setStyleSheet("""
            QWidget {
                background-color: #2d2d2d;
                border-bottom: 1px solid #3d3d3d;
            }
            QLineEdit {
                background-color: #1e1e1e;
                border: 1px solid #3d3d3d;
                border-radius: 3px;
                padding: 5px;
                color: #d4d4d4;
                font-size: 12px;
            }
            QLineEdit:focus {
                border: 1px solid #007acc;
            }
            QPushButton {
                background-color: #0e639c;
                border: none;
                border-radius: 3px;
                padding: 5px 10px;
                color: white;
                font-size: 11px;
            }
            QPushButton:hover {
                background-color: #1177bb;
            }
            QPushButton:pressed {
                background-color: #005a9e;
            }
            QCheckBox {
                color: #d4d4d4;
                font-size: 11px;
            }
            QCheckBox::indicator {
                width: 13px;
                height: 13px;
            }
            QCheckBox::indicator:unchecked {
                background-color: #1e1e1e;
                border: 1px solid #3d3d3d;
            }
            QCheckBox::indicator:checked {
                background-color: #007acc;
                border: 1px solid #007acc;
            }
            QLabel {
                color: #d4d4d4;
                font-size: 11px;
            }
        """)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 5, 10, 5)
        layout.setSpacing(8)

        # Search input
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Find...")
        self.search_input.setFixedWidth(200)
        self.search_input.textChanged.connect(self.on_search_text_changed)
        self.search_input.returnPressed.connect(self.findNext.emit)
        layout.addWidget(self.search_input)

        # Navigation buttons
        self.prev_button = QPushButton("↑")
        self.prev_button.setFixedSize(25, 25)
        self.prev_button.setToolTip("Find Previous (Shift+Enter)")
        self.prev_button.clicked.connect(self.findPrevious.emit)
        layout.addWidget(self.prev_button)

        self.next_button = QPushButton("↓")
        self.next_button.setFixedSize(25, 25)
        self.next_button.setToolTip("Find Next (Enter)")
        self.next_button.clicked.connect(self.findNext.emit)
        layout.addWidget(self.next_button)

        # Match count label
        self.match_label = QLabel("No matches")
        self.match_label.setFixedWidth(80)
        layout.addWidget(self.match_label)

        # Options
        self.case_sensitive_cb = QCheckBox("Aa")
        self.case_sensitive_cb.setToolTip("Match Case")
        self.case_sensitive_cb.toggled.connect(self.on_options_changed)
        layout.addWidget(self.case_sensitive_cb)

        self.whole_word_cb = QCheckBox("Ab")
        self.whole_word_cb.setToolTip("Match Whole Word")
        self.whole_word_cb.toggled.connect(self.on_options_changed)
        layout.addWidget(self.whole_word_cb)

        self.regex_cb = QCheckBox(".*")
        self.regex_cb.setToolTip("Use Regular Expression")
        self.regex_cb.toggled.connect(self.on_options_changed)
        layout.addWidget(self.regex_cb)

        layout.addStretch()

        # Close button
        self.close_button = QPushButton("×")
        self.close_button.setFixedSize(25, 25)
        self.close_button.setToolTip("Close (Escape)")
        self.close_button.clicked.connect(self.close_search)
        layout.addWidget(self.close_button)

        # Initially hidden
        self.hide()

    def setup_shortcuts(self):
        """Set up keyboard shortcuts."""
        # Escape to close
        escape_action = QAction(self)
        escape_action.setShortcut(QKeySequence(Qt.Key.Key_Escape))
        escape_action.triggered.connect(self.close_search)
        self.addAction(escape_action)

        # Shift+Enter for previous
        shift_enter_action = QAction(self)
        shift_enter_action.setShortcut(QKeySequence("Shift+Return"))
        shift_enter_action.triggered.connect(self.findPrevious.emit)
        self.addAction(shift_enter_action)

    def show_search(self):
        """Show the search widget and focus on input."""
        self.show()
        self.search_input.setFocus()
        self.search_input.selectAll()

    def close_search(self):
        """Close the search widget."""
        self.hide()
        self.closeRequested.emit()

    def on_search_text_changed(self, text):
        """Handle search text changes."""
        options = self.get_search_options()
        self.searchRequested.emit(text, options)

    def on_options_changed(self):
        """Handle search options changes."""
        text = self.search_input.text()
        if text:
            options = self.get_search_options()
            self.searchRequested.emit(text, options)

    def get_search_options(self):
        """Get current search options."""
        return {
            'case_sensitive': self.case_sensitive_cb.isChecked(),
            'whole_word': self.whole_word_cb.isChecked(),
            'regex': self.regex_cb.isChecked()
        }

    def update_match_count(self, current, total):
        """Update the match count display."""
        if total == 0:
            self.match_label.setText("No matches")
        else:
            self.match_label.setText(f"{current}/{total}")

    def set_search_text(self, text):
        """Set the search text programmatically."""
        self.search_input.setText(text)

    def get_search_text(self):
        """Get the current search text."""
        return self.search_input.text()
