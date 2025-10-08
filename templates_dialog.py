from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QPushButton,
                            QListWidget, QLabel, QMessageBox, QSplitter)
from PyQt6.QtCore import Qt
from template_editor_dialog import TemplateEditorDialog
from ui.code_editor import CodeEditor
from ui.syntax_highlighter import RubySyntaxHighlighter

class TemplatesDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.settings_manager = parent.settings_manager if parent else None
        self.setWindowTitle("Ruby Code Templates")
        self.setMinimumWidth(700)
        self.setMinimumHeight(500)
        
        # Create layout
        layout = QVBoxLayout()
        
        # Add title and description
        title_label = QLabel("Ruby Code Templates")
        title_label.setStyleSheet("font-size: 16px; font-weight: bold;")
        layout.addWidget(title_label)
        
        desc_label = QLabel("Select a template to insert into your code or create your own templates.")
        desc_label.setWordWrap(True)
        layout.addWidget(desc_label)
        
        # Create splitter for list and preview
        splitter = QSplitter(Qt.Orientation.Horizontal)
        
        # Left panel - template list
        list_panel = QListWidget()
        self.templates_list = QListWidget()
        self.templates_list.currentItemChanged.connect(self.show_template_details)
        self.templates_list.setStyleSheet("""
            QListWidget {
                background-color: #000000;
                color: #FFFFFF;
                border: none;
                padding: 5px;
                font-family: 'Arial';
                font-size: 10pt;
            }
        """)
        # Set maximum width for templates list to prevent it from expanding too much
        self.templates_list.setMaximumWidth(150)
        splitter.addWidget(self.templates_list)
        
        # Right panel - template details
        details_panel = QDialog()
        details_layout = QVBoxLayout(details_panel)
        
        self.description_label = QLabel()
        self.description_label.setStyleSheet("color: yellow;")
        self.description_label.setWordWrap(True)
        
        details_layout.addWidget(QLabel("Template Description:"))
        details_layout.addWidget(self.description_label)
        details_layout.addWidget(QLabel("Ruby Code Preview:"))
        
        self.code_preview = CodeEditor(settings_manager=self.settings_manager)
        self.code_preview.setReadOnly(True)
        
        # Apply settings using SettingsManager without hardcoding values
        if self.settings_manager:
            self.settings_manager.apply_code_editor_settings(self.code_preview)
        
        # Set up syntax highlighter for Ruby
        self.ruby_highlighter = RubySyntaxHighlighter(self.code_preview.document(), self.settings_manager)
        
        details_layout.addWidget(self.code_preview)
        splitter.addWidget(details_panel)
        
        # Set initial splitter sizes
        splitter.setSizes([100, 500])
        
        layout.addWidget(splitter)
        
        # Create buttons
        button_layout = QHBoxLayout()
        self.new_button = QPushButton("New Template")
        self.new_button.clicked.connect(self.create_new_template)
        self.edit_button = QPushButton("Edit Template")
        self.edit_button.clicked.connect(self.edit_template)
        self.insert_button = QPushButton("Insert Template")
        self.insert_button.clicked.connect(self.insert_template)
        self.close_button = QPushButton("Close")
        self.close_button.clicked.connect(self.close)
        button_layout.addWidget(self.new_button)
        button_layout.addWidget(self.edit_button)
        button_layout.addWidget(self.insert_button)
        button_layout.addWidget(self.close_button)
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
        
        # Load templates
        self.load_templates()

    def load_templates(self):
        """Load templates into the list widget."""
        from templates_manager import TemplatesManager
        self.templates_manager = TemplatesManager()
        templates = self.templates_manager.load_templates()
        
        self.templates_list.clear()
        for name, template in templates.items():
            self.templates_list.addItem(template["name"])
            
        # Select first item if available
        if self.templates_list.count() > 0:
            self.templates_list.setCurrentRow(0)

    def show_template_details(self, current, previous):
        """Show details of the selected template."""
        if current is None:
            return
            
        # Get the template name from the list item
        template_name = current.text()
        
        # Find the template key that matches this name
        templates = self.templates_manager.load_templates()
        template_key = None
        for key, template in templates.items():
            if template["name"] == template_name:
                template_key = key
                break
                
        if template_key:
            template = templates[template_key]
            self.description_label.setText(template["description"])
            self.code_preview.setPlainText(template["code"])
            
            # Enable edit button only for user templates
            self.edit_button.setEnabled(template_key.startswith("user_"))

    def create_new_template(self):
        """Open the template editor dialog to create a new template."""
        dialog = TemplateEditorDialog(self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            # Reload templates to show the new one
            self.load_templates()
            
    def edit_template(self):
        """Edit the selected template if it's a user template."""
        current_item = self.templates_list.currentItem()
        if current_item is None:
            QMessageBox.warning(self, "Warning", "Please select a template first")
            return
            
        # Get the template name from the list item
        template_name = current_item.text()
        
        # Find the template key that matches this name
        templates = self.templates_manager.load_templates()
        template_key = None
        for key, template in templates.items():
            if template["name"] == template_name:
                template_key = key
                break
                
        # Only edit user templates
        if template_key and template_key.startswith("user_"):
            template = templates[template_key]
            dialog = TemplateEditorDialog(self, template_name=template_name, template_data=template)
            if dialog.exec() == QDialog.DialogCode.Accepted:
                # Reload templates to show the updated one
                self.load_templates()
        else:
            QMessageBox.warning(self, "Warning", 
                "Built-in templates cannot be edited. Create a new template instead.")

    def insert_template(self):
        """Insert the selected template into the editor."""
        current_item = self.templates_list.currentItem()
        if current_item is None:
            QMessageBox.warning(self, "Warning", "Please select a template first")
            return
            
        # Get the template name from the list item
        template_name = current_item.text()
        
        # Find the template key that matches this name
        templates = self.templates_manager.load_templates()
        template_key = None
        for key, template in templates.items():
            if template["name"] == template_name:
                template_key = key
                break
                
        if template_key:
            template = templates[template_key]
            self.parent().code_editor.insertPlainText(template["code"])
            self.close()
        else:
            QMessageBox.warning(self, "Warning", "Could not find the selected template") 