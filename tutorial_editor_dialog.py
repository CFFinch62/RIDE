from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QPushButton,
                            QLabel, QLineEdit, QTextEdit, QListWidget, QListWidgetItem, QMessageBox)
from PyQt6.QtCore import Qt
import json
from tutorial_manager import TutorialManager

class TutorialEditorDialog(QDialog):
    def __init__(self, parent=None, tutorial_name=None):
        super().__init__(parent)
        self.tutorial_name = tutorial_name
        self.settings_manager = parent.settings_manager if parent else None
        self.tutorial_manager = TutorialManager()
        self.setWindowTitle("Create Tutorial" if not tutorial_name else "Edit Tutorial")
        self.setMinimumWidth(800)
        self.setMinimumHeight(600)
        
        # Create layout
        layout = QVBoxLayout()
        
        # Name input
        name_layout = QHBoxLayout()
        name_layout.addWidget(QLabel("Tutorial Name:"))
        self.name_input = QLineEdit()
        self.name_input.setStyleSheet("""
            QLineEdit {
                background-color: #000066;
                color: yellow;
                border: none;
                padding: 5px;
            }
        """)
        if tutorial_name:
            self.name_input.setText(tutorial_name)
            self.name_input.setReadOnly(True)  # Don't allow editing the name of existing tutorials
        name_layout.addWidget(self.name_input)
        
        # Add Load Tutorial button
        self.load_button = QPushButton("Load Tutorial")
        self.load_button.clicked.connect(self.load_tutorial_dialog)
        name_layout.addWidget(self.load_button)
        
        layout.addLayout(name_layout)
        
        # Title input
        title_layout = QHBoxLayout()
        title_layout.addWidget(QLabel("Tutorial Title:"))
        self.title_input = QLineEdit()
        self.title_input.setStyleSheet("""
            QLineEdit {
                background-color: #000066;
                color: yellow;
                border: none;
                padding: 5px;
            }
        """)
        title_layout.addWidget(self.title_input)
        layout.addLayout(title_layout)
        
        # Steps list and controls
        steps_layout = QVBoxLayout()
        steps_layout.addWidget(QLabel("Steps:"))
        
        # Steps list
        self.steps_list = QListWidget()
        self.steps_list.setStyleSheet("""
            QListWidget {
                background-color: #000066;
                color: yellow;
                border: none;
                padding: 5px;
            }
        """)
        self.steps_list.currentItemChanged.connect(self.load_step)
        steps_layout.addWidget(self.steps_list)
        
        # Step controls
        step_controls = QHBoxLayout()
        self.add_step_button = QPushButton("Add Step")
        self.add_step_button.clicked.connect(self.add_step)
        self.delete_step_button = QPushButton("Delete Step")
        self.delete_step_button.clicked.connect(self.delete_step)
        step_controls.addWidget(self.add_step_button)
        step_controls.addWidget(self.delete_step_button)
        steps_layout.addLayout(step_controls)
        
        layout.addLayout(steps_layout)
        
        # Step editor
        step_editor_layout = QVBoxLayout()
        step_editor_layout.addWidget(QLabel("Step Editor:"))
        
        # Step title
        step_title_layout = QHBoxLayout()
        step_title_layout.addWidget(QLabel("Title:"))
        self.step_title_input = QLineEdit()
        self.step_title_input.setStyleSheet("""
            QLineEdit {
                background-color: #000066;
                color: yellow;
                border: none;
                padding: 5px;
            }
        """)
        step_title_layout.addWidget(self.step_title_input)
        step_editor_layout.addLayout(step_title_layout)
        
        # Step content
        step_editor_layout.addWidget(QLabel("Content:"))
        self.step_content_input = QTextEdit()
        self.step_content_input.setStyleSheet("""
            QTextEdit {
                background-color: #000066;
                color: yellow;
                border: none;
                padding: 5px;
            }
        """)
        step_editor_layout.addWidget(self.step_content_input)
        
        # Step action
        step_action_layout = QHBoxLayout()
        step_action_layout.addWidget(QLabel("Action:"))
        self.step_action_input = QLineEdit()
        self.step_action_input.setStyleSheet("""
            QLineEdit {
                background-color: #000066;
                color: yellow;
                border: none;
                padding: 5px;
            }
        """)
        self.step_action_input.setPlaceholderText("none, highlight_areas, highlight_button, set_code")
        step_action_layout.addWidget(self.step_action_input)
        step_editor_layout.addLayout(step_action_layout)
        
        # Step params
        step_params_layout = QHBoxLayout()
        step_params_layout.addWidget(QLabel("Params:"))
        self.step_params_input = QLineEdit()
        self.step_params_input.setStyleSheet("""
            QLineEdit {
                background-color: #000066;
                color: yellow;
                border: none;
                padding: 5px;
            }
        """)
        self.step_params_input.setPlaceholderText("JSON format, e.g., {\"button\": \"run\"}")
        step_params_layout.addWidget(self.step_params_input)
        step_editor_layout.addLayout(step_params_layout)
        
        # Save step button
        self.save_step_button = QPushButton("Save Step")
        self.save_step_button.clicked.connect(self.save_step)
        step_editor_layout.addWidget(self.save_step_button)
        
        layout.addLayout(step_editor_layout)
        
        # Dialog buttons
        button_layout = QHBoxLayout()
        self.save_button = QPushButton("Save Tutorial")
        self.save_button.clicked.connect(self.save_tutorial)
        self.cancel_button = QPushButton("Cancel")
        self.cancel_button.clicked.connect(self.reject)
        button_layout.addWidget(self.save_button)
        button_layout.addWidget(self.cancel_button)
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
        
        # Load tutorial if editing
        if tutorial_name:
            self.load_tutorial()

    def load_tutorial_dialog(self):
        """Show a dialog to select and load an existing tutorial."""
        try:
            tutorials = list(self.tutorial_manager.load_tutorials().keys())

            if not tutorials:
                QMessageBox.warning(self, "Warning", "No tutorials found")
                return
                
            # Create dialog to select tutorial
            dialog = QDialog(self)
            dialog.setWindowTitle("Load Tutorial")
            dialog.setMinimumWidth(400)
            dialog.setMinimumHeight(300)
            layout = QVBoxLayout()
            
            # Create list widget for tutorials
            list_widget = QListWidget()
            list_widget.setStyleSheet("""
                QListWidget {
                    background-color: #000066;
                    color: yellow;
                    border: none;
                    padding: 5px;
                }
            """)
            for tutorial in sorted(tutorials):
                list_widget.addItem(tutorial)
            layout.addWidget(list_widget)
            
            # Add buttons
            button_layout = QHBoxLayout()
            load_button = QPushButton("Load")
            cancel_button = QPushButton("Cancel")
            button_layout.addWidget(load_button)
            button_layout.addWidget(cancel_button)
            layout.addLayout(button_layout)
            
            # Connect buttons
            load_button.clicked.connect(dialog.accept)
            cancel_button.clicked.connect(dialog.reject)
            
            dialog.setLayout(layout)
            
            if dialog.exec() == QDialog.DialogCode.Accepted:
                selected_item = list_widget.currentItem()
                if selected_item:
                    tutorial_name = selected_item.text()
                    self.tutorial_name = tutorial_name
                    self.name_input.setText(tutorial_name)
                    self.name_input.setReadOnly(True)
                    self.setWindowTitle(f"Edit Tutorial: {tutorial_name}")
                    self.load_tutorial()
                    
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load tutorials: {str(e)}")

    def load_tutorial(self):
        """Load an existing tutorial for editing."""
        tutorial_data = self.tutorial_manager.get_tutorial(self.tutorial_name)
        if not tutorial_data:
            QMessageBox.warning(self, "Error", f"Tutorial not found: {self.tutorial_name}")
            return

        # Set the title
        self.title_input.setText(tutorial_data.get("title", ""))

        # Clear and populate the steps list, storing each step's full data on its item
        self.steps_list.clear()
        for step in tutorial_data.get("steps", []):
            item = QListWidgetItem(step.get("title", "Untitled Step"))
            item.setData(Qt.ItemDataRole.UserRole, step)
            self.steps_list.addItem(item)

        # Select the first step if available
        if self.steps_list.count() > 0:
            self.steps_list.setCurrentRow(0)

    def add_step(self):
        """Add a new step to the tutorial."""
        new_step = {"title": "New Step", "content": "", "action": "none", "params": {}}
        item = QListWidgetItem(new_step["title"])
        item.setData(Qt.ItemDataRole.UserRole, new_step)
        self.steps_list.addItem(item)
        self.steps_list.setCurrentItem(item)

    def delete_step(self):
        """Delete the selected step."""
        current_row = self.steps_list.currentRow()
        if current_row >= 0:
            self.steps_list.takeItem(current_row)

    def load_step(self, current, previous):
        """Load the selected step for editing."""
        if current is None:
            return

        step = current.data(Qt.ItemDataRole.UserRole) or {}
        self.step_title_input.setText(step.get("title", ""))
        self.step_content_input.setPlainText(step.get("content", ""))
        self.step_action_input.setText(step.get("action", "none"))
        self.step_params_input.setText(json.dumps(step.get("params", {})))

    def save_step(self):
        """Save the current step."""
        current_item = self.steps_list.currentItem()
        if current_item is None:
            return

        # Get step data
        title = self.step_title_input.text().strip()
        content = self.step_content_input.toPlainText().strip()
        action = self.step_action_input.text().strip() or "none"

        # Parse params if provided
        params = {}
        params_text = self.step_params_input.text().strip()
        if params_text:
            try:
                params = json.loads(params_text)
            except json.JSONDecodeError:
                QMessageBox.warning(self, "Warning", "Invalid params format. Use JSON format.")
                return

        # Update the step in the list
        current_item.setText(title)
        current_item.setData(Qt.ItemDataRole.UserRole, {
            "title": title,
            "content": content,
            "action": action,
            "params": params
        })

    def save_tutorial(self):
        """Save the tutorial and close the dialog."""
        name = self.name_input.text().strip()
        title = self.title_input.text().strip()

        if not name:
            QMessageBox.warning(self, "Warning", "Please enter a tutorial name")
            return

        if not title:
            QMessageBox.warning(self, "Warning", "Please enter a tutorial title")
            return

        # Collect all steps, preferring each item's saved data
        steps = []
        for i in range(self.steps_list.count()):
            item = self.steps_list.item(i)
            step = item.data(Qt.ItemDataRole.UserRole) or {
                "title": item.text(),
                "content": "",
                "action": "none",
                "params": {}
            }
            steps.append(step)

        self.tutorial_manager.add_tutorial(name, title, steps)
        self.accept()