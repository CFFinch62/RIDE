from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QPushButton,
                            QLabel, QLineEdit, QTextEdit, QMessageBox)
from PyQt6.QtCore import Qt
from ui.code_editor import CodeEditor
from ui.syntax_highlighter import RubySyntaxHighlighter

class TemplateEditorDialog(QDialog):
    def __init__(self, parent=None, template_name=None, template_data=None):
        super().__init__(parent)
        self.template_name = template_name
        self.template_data = template_data
        self.settings_manager = parent.settings_manager if parent else None
        self.setWindowTitle("Create Ruby Template" if not template_name else "Edit Ruby Template")
        self.setMinimumWidth(600)
        self.setMinimumHeight(500)
        
        # Create layout
        layout = QVBoxLayout()
        
        # Instructions label
        instructions_label = QLabel("Create a Ruby code template that you can quickly insert into your projects.")
        instructions_label.setWordWrap(True)
        layout.addWidget(instructions_label)
        
        # Name input
        name_layout = QHBoxLayout()
        name_layout.addWidget(QLabel("Template Name:"))
        self.name_input = QLineEdit()
        self.name_input.setStyleSheet("""
            QLineEdit {
                background-color: #000066;
                color: yellow;
                border: none;
                padding: 5px;
            }
        """)
        if template_name:
            self.name_input.setText(template_name)
        name_layout.addWidget(self.name_input)
        layout.addLayout(name_layout)
        
        # Description input
        desc_layout = QVBoxLayout()
        desc_layout.addWidget(QLabel("Description:"))
        self.desc_input = QTextEdit()
        self.desc_input.setStyleSheet("""
            QTextEdit {
                background-color: #000066;
                color: yellow;
                border: none;
                padding: 5px;
            }
        """)
        if template_data and "description" in template_data:
            self.desc_input.setPlainText(template_data["description"])
        self.desc_input.setMaximumHeight(100)
        desc_layout.addWidget(self.desc_input)
        layout.addLayout(desc_layout)
        
        # Code editor
        layout.addWidget(QLabel("Ruby Template Code:"))
        self.code_editor = CodeEditor(settings_manager=self.settings_manager)
        
        # Apply settings using SettingsManager
        if self.settings_manager:
            # Temporarily update settings for the code editor
            self.settings_manager.update_code_editor_settings(
                font_family="Consolas",
                font_size=12,
                text_color="#FFFF00",  # Yellow
                background_color="#000066"  # Dark blue
            )
            self.settings_manager.apply_code_editor_settings(self.code_editor)
            
        # Set up syntax highlighter for Ruby
        self.ruby_highlighter = RubySyntaxHighlighter(self.code_editor.document(), self.settings_manager)
        
        # Set default template if creating a new one
        if template_data and "code" in template_data:
            self.code_editor.setPlainText(template_data["code"])
        else:
            default_template = """# Ruby Template
# Created: {0}

# Description: 
# <add description here>

def example_method(param1, param2 = nil)
  # Your code here
  puts "Example method with #{param1} and #{param2}"
end

""".format(self.get_current_date())
            self.code_editor.setPlainText(default_template)
            
        layout.addWidget(self.code_editor)
        
        # Template hints
        hints_label = QLabel("Tips: Use Ruby conventions like snake_case for methods and variables. "
                        "Consider adding comments to explain your template's purpose.")
        hints_label.setWordWrap(True)
        hints_label.setStyleSheet("color: yellow; font-style: italic;")
        layout.addWidget(hints_label)
        
        # Buttons
        button_layout = QHBoxLayout()
        self.save_button = QPushButton("Save Template")
        self.save_button.clicked.connect(self.save_template)
        self.cancel_button = QPushButton("Cancel")
        self.cancel_button.clicked.connect(self.reject)
        button_layout.addWidget(self.save_button)
        button_layout.addWidget(self.cancel_button)
        layout.addLayout(button_layout)
        
        self.setLayout(layout)

    def save_template(self):
        """Save the template and close the dialog."""
        name = self.name_input.text().strip()
        description = self.desc_input.toPlainText().strip()
        code = self.code_editor.toPlainText().strip()
        
        if not name:
            QMessageBox.warning(self, "Warning", "Please enter a template name")
            return
            
        if not code:
            QMessageBox.warning(self, "Warning", "Please enter template code")
            return
            
        # Create template data
        template_data = {
            "name": name,
            "description": description,
            "code": code
        }
        
        # Save to user templates
        from templates_manager import TemplatesManager
        templates_manager = TemplatesManager()
        templates_manager.add_user_template(name, template_data)
        
        self.accept()
        
    def get_current_date(self):
        """Get the current date as a string."""
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d") 