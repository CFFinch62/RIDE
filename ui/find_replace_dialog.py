from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLineEdit, 
                            QPushButton, QCheckBox, QLabel, QGroupBox, QGridLayout)
from PyQt6.QtGui import QKeySequence, QAction
from PyQt6.QtCore import Qt, pyqtSignal
import re

class FindReplaceDialog(QDialog):
    """
    A comprehensive find and replace dialog for text editors.
    """
    
    # Signals
    findRequested = pyqtSignal(str, dict)  # search_text, options
    replaceRequested = pyqtSignal(str, str, dict)  # find_text, replace_text, options
    replaceAllRequested = pyqtSignal(str, str, dict)  # find_text, replace_text, options
    findNext = pyqtSignal()
    findPrevious = pyqtSignal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Find and Replace")
        self.setModal(False)
        self.resize(400, 250)
        self.setup_ui()
        self.setup_shortcuts()
        
    def setup_ui(self):
        """Set up the dialog UI."""
        self.setStyleSheet("""
            QDialog {
                background-color: #2d2d2d;
                color: #d4d4d4;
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
                padding: 8px 15px;
                color: white;
                font-size: 11px;
                min-width: 80px;
            }
            QPushButton:hover {
                background-color: #1177bb;
            }
            QPushButton:pressed {
                background-color: #005a9e;
            }
            QPushButton:disabled {
                background-color: #404040;
                color: #808080;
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
                font-size: 12px;
            }
            QGroupBox {
                color: #d4d4d4;
                font-size: 12px;
                font-weight: bold;
                border: 1px solid #3d3d3d;
                border-radius: 3px;
                margin-top: 10px;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
        """)
        
        layout = QVBoxLayout(self)
        layout.setSpacing(10)
        
        # Find and Replace inputs
        inputs_layout = QGridLayout()
        
        # Find input
        inputs_layout.addWidget(QLabel("Find:"), 0, 0)
        self.find_input = QLineEdit()
        self.find_input.textChanged.connect(self.on_find_text_changed)
        self.find_input.returnPressed.connect(self.find_next)
        inputs_layout.addWidget(self.find_input, 0, 1)
        
        # Replace input
        inputs_layout.addWidget(QLabel("Replace:"), 1, 0)
        self.replace_input = QLineEdit()
        self.replace_input.returnPressed.connect(self.replace_current)
        inputs_layout.addWidget(self.replace_input, 1, 1)
        
        layout.addLayout(inputs_layout)
        
        # Options group
        options_group = QGroupBox("Options")
        options_layout = QVBoxLayout(options_group)
        
        self.case_sensitive_cb = QCheckBox("Match case")
        self.case_sensitive_cb.toggled.connect(self.on_options_changed)
        options_layout.addWidget(self.case_sensitive_cb)
        
        self.whole_word_cb = QCheckBox("Match whole word")
        self.whole_word_cb.toggled.connect(self.on_options_changed)
        options_layout.addWidget(self.whole_word_cb)
        
        self.regex_cb = QCheckBox("Use regular expressions")
        self.regex_cb.toggled.connect(self.on_options_changed)
        options_layout.addWidget(self.regex_cb)
        
        layout.addWidget(options_group)
        
        # Buttons
        buttons_layout = QHBoxLayout()
        
        self.find_next_btn = QPushButton("Find Next")
        self.find_next_btn.clicked.connect(self.find_next)
        self.find_next_btn.setEnabled(False)
        buttons_layout.addWidget(self.find_next_btn)
        
        self.find_prev_btn = QPushButton("Find Previous")
        self.find_prev_btn.clicked.connect(self.find_previous)
        self.find_prev_btn.setEnabled(False)
        buttons_layout.addWidget(self.find_prev_btn)
        
        buttons_layout.addStretch()
        
        self.replace_btn = QPushButton("Replace")
        self.replace_btn.clicked.connect(self.replace_current)
        self.replace_btn.setEnabled(False)
        buttons_layout.addWidget(self.replace_btn)
        
        self.replace_all_btn = QPushButton("Replace All")
        self.replace_all_btn.clicked.connect(self.replace_all)
        self.replace_all_btn.setEnabled(False)
        buttons_layout.addWidget(self.replace_all_btn)
        
        self.close_btn = QPushButton("Close")
        self.close_btn.clicked.connect(self.close)
        buttons_layout.addWidget(self.close_btn)
        
        layout.addLayout(buttons_layout)
        
    def setup_shortcuts(self):
        """Set up keyboard shortcuts."""
        # F3 for find next
        find_next_action = QAction(self)
        find_next_action.setShortcut(QKeySequence(Qt.Key.Key_F3))
        find_next_action.triggered.connect(self.find_next)
        self.addAction(find_next_action)
        
        # Shift+F3 for find previous
        find_prev_action = QAction(self)
        find_prev_action.setShortcut(QKeySequence("Shift+F3"))
        find_prev_action.triggered.connect(self.find_previous)
        self.addAction(find_prev_action)
        
        # Escape to close
        escape_action = QAction(self)
        escape_action.setShortcut(QKeySequence(Qt.Key.Key_Escape))
        escape_action.triggered.connect(self.close)
        self.addAction(escape_action)
        
    def on_find_text_changed(self, text):
        """Handle find text changes."""
        has_text = bool(text.strip())
        self.find_next_btn.setEnabled(has_text)
        self.find_prev_btn.setEnabled(has_text)
        self.replace_btn.setEnabled(has_text)
        self.replace_all_btn.setEnabled(has_text)
        
        if has_text:
            options = self.get_search_options()
            self.findRequested.emit(text, options)
            
    def on_options_changed(self):
        """Handle search options changes."""
        text = self.find_input.text()
        if text:
            options = self.get_search_options()
            self.findRequested.emit(text, options)
            
    def get_search_options(self):
        """Get current search options."""
        return {
            'case_sensitive': self.case_sensitive_cb.isChecked(),
            'whole_word': self.whole_word_cb.isChecked(),
            'regex': self.regex_cb.isChecked()
        }
        
    def replace_current(self):
        """Replace the current selection."""
        find_text = self.find_input.text()
        replace_text = self.replace_input.text()
        if find_text:
            options = self.get_search_options()
            self.replaceRequested.emit(find_text, replace_text, options)
            
    def replace_all(self):
        """Replace all occurrences."""
        find_text = self.find_input.text()
        replace_text = self.replace_input.text()
        if find_text:
            options = self.get_search_options()
            self.replaceAllRequested.emit(find_text, replace_text, options)
            
    def set_find_text(self, text):
        """Set the find text programmatically."""
        self.find_input.setText(text)
        
    def show_and_focus(self):
        """Show the dialog and focus on the find input."""
        self.show()
        self.find_input.setFocus()
        self.find_input.selectAll()
        self.raise_()
        self.activateWindow()
