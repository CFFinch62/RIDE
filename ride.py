import sys
import re
import traceback
import time
import os
import tempfile
import subprocess
import webbrowser
from datetime import datetime
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                            QHBoxLayout, QTextEdit, QPushButton, QLabel,
                            QSplitter, QComboBox, QFrame, QMessageBox,
                            QProgressBar, QStatusBar, QTabWidget, QFileDialog,
                            QListWidget, QListWidgetItem, QInputDialog, QLineEdit, QDialog, QToolBar,
                            QGroupBox, QMenu, QMenuBar)
from PyQt6.QtCore import Qt, QUrl, QProcess, QTimer, QProcessEnvironment, QThread, pyqtSignal, QSize
from PyQt6.QtGui import QFont, QTextCharFormat, QColor, QAction, QDesktopServices, QTextCursor, QIcon, QPixmap, QKeyEvent, QKeySequence
from settings_manager import SettingsManager
from settings_dialog import SettingsDialog
from ui.code_editor import CodeEditor, CodeEditorWithSearch
from ui.find_replace_dialog import FindReplaceDialog
from ui.global_search_dialog import GlobalSearchDialog
from ui.syntax_highlighter import RubySyntaxHighlighter
from ui.terminal_widget import TerminalWidget
from ui.file_browser_widget import FileTreeWidget
from ui.console_widget import ConsoleWidget
from templates_manager import TemplatesManager
from helper_manager import HelperManager
from data_files_manager import DataFilesManager
from template_editor_dialog import TemplateEditorDialog
from templates_dialog import TemplatesDialog
from tutorial_dialog import TutorialDialog
from tutorial_editor_dialog import TutorialEditorDialog
from tutorial_manager import TutorialManager
from debug_panel import DebugPanel
from pathlib import Path
from scat_integration import SCATAnalysisWidget

# Set Qt platform plugin path
os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = '/opt/anaconda3/lib/python3.12/site-packages/PyQt6/Qt6/plugins/platforms'

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # Initialize managers first
        self.settings_manager = SettingsManager()
        self.templates_manager = TemplatesManager()
        self.helper_manager = HelperManager()
        self.data_files_manager = DataFilesManager()

        # Set up the main window
        self.setWindowTitle("RIDE - Ruby Integrated Development Environment")
        self.setGeometry(100, 100, 1200, 800)

        # Center the window on screen
        self._center_window()

        # Create menu bar
        menu_bar = self.menuBar()

        # File menu
        file_menu = menu_bar.addMenu("File")

        # New project action
        new_project_action = QAction("New Project", self)
        new_project_action.triggered.connect(self.create_new_project)
        file_menu.addAction(new_project_action)

        # New file action
        new_file_action = QAction("New File", self)
        new_file_action.triggered.connect(self.create_new_file)
        file_menu.addAction(new_file_action)

        file_menu.addSeparator()

        # Save action
        save_action = QAction("Save", self)
        save_action.setShortcut("Ctrl+S")
        save_action.triggered.connect(self.save_current_file)
        file_menu.addAction(save_action)

        # Save As action
        save_as_action = QAction("Save As...", self)
        save_as_action.setShortcut("Ctrl+Shift+S")
        save_as_action.triggered.connect(self.save_file_as)
        file_menu.addAction(save_as_action)

        file_menu.addSeparator()

        # Settings action
        settings_action = QAction("Settings", self)
        settings_action.triggered.connect(self.show_settings_dialog)
        file_menu.addAction(settings_action)

        file_menu.addSeparator()

        # Exit action
        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        # Edit menu
        edit_menu = menu_bar.addMenu("Edit")

        # Find action (no shortcut here - handled by individual editors)
        find_action = QAction("Find", self)
        find_action.triggered.connect(self.show_find)
        edit_menu.addAction(find_action)

        # Find and Replace action
        find_replace_action = QAction("Find and Replace", self)
        find_replace_action.setShortcut("Ctrl+H")
        find_replace_action.triggered.connect(self.show_find_replace)
        edit_menu.addAction(find_replace_action)

        # Find in Files action
        find_in_files_action = QAction("Find in Files", self)
        find_in_files_action.setShortcut("Ctrl+Shift+F")
        find_in_files_action.triggered.connect(self.show_global_search)
        edit_menu.addAction(find_in_files_action)

        edit_menu.addSeparator()

        # Indent action
        indent_action = QAction("Indent", self)
        indent_action.setShortcut("Tab")
        indent_action.triggered.connect(self.indent_text)
        edit_menu.addAction(indent_action)

        # Dedent action
        dedent_action = QAction("Dedent", self)
        dedent_action.setShortcut("Shift+Tab")
        dedent_action.triggered.connect(self.dedent_text)
        edit_menu.addAction(dedent_action)

        # Run menu
        run_menu = menu_bar.addMenu("Run")
        run_action = QAction("Run Current File", self)
        run_action.setShortcut("F5")
        run_action.triggered.connect(self.run_current_file)
        run_menu.addAction(run_action)

        # Add action to run in terminal
        run_in_terminal_action = QAction("Run in Terminal", self)
        run_in_terminal_action.setShortcut("F6")
        run_in_terminal_action.triggered.connect(self.run_in_terminal)
        run_menu.addAction(run_in_terminal_action)

        # Terminal menu
        terminal_menu = menu_bar.addMenu("Terminal")

        # Show/Hide Terminal action
        toggle_terminal_action = QAction("Toggle Terminal", self)
        toggle_terminal_action.setShortcut("Ctrl+`")  # Common shortcut in many IDEs
        toggle_terminal_action.triggered.connect(self.toggle_terminal)
        terminal_menu.addAction(toggle_terminal_action)

        # Restart Terminal action
        restart_terminal_action = QAction("Restart Terminal", self)
        restart_terminal_action.triggered.connect(lambda: self.terminal_widget.restart())
        terminal_menu.addAction(restart_terminal_action)

        # Debug menu
        debug_menu = menu_bar.addMenu("Debug")

        # Toggle Debug panel action
        toggle_debug_action = QAction("Toggle Debug Panel", self)
        toggle_debug_action.setShortcut("Ctrl+Shift+D")
        toggle_debug_action.triggered.connect(self.toggle_debug_panel)
        debug_menu.addAction(toggle_debug_action)

        # Add debugger actions
        debug_menu.addSeparator()

        add_puts_debug_action = QAction("Add puts Debug", self)
        add_puts_debug_action.triggered.connect(lambda: self.insert_debug_code("puts \"DEBUG: \""))
        debug_menu.addAction(add_puts_debug_action)

        add_inspect_action = QAction("Add Object Inspection", self)
        add_inspect_action.triggered.connect(lambda: self.insert_debug_code("p "))
        debug_menu.addAction(add_inspect_action)

        add_var_track_action = QAction("Add Variable Tracking", self)
        add_var_track_action.triggered.connect(lambda: self.insert_debug_code("puts \"[var] = \\#{}\".inspect"))
        debug_menu.addAction(add_var_track_action)

        add_binding_irb_action = QAction("Add binding.irb", self)
        add_binding_irb_action.triggered.connect(lambda: self.insert_debug_code("require 'irb'; binding.irb"))
        debug_menu.addAction(add_binding_irb_action)

        debug_menu.addSeparator()

        analyze_code_action = QAction("Analyze Code", self)
        analyze_code_action.triggered.connect(self.analyze_code_for_debugging)
        debug_menu.addAction(analyze_code_action)

        # Help menu
        help_menu = menu_bar.addMenu("Help")
        welcome_action = QAction("Welcome", self)
        welcome_action.triggered.connect(self.show_welcome_dialog)
        help_menu.addAction(welcome_action)

        # Add Tutorials menu item
        tutorials_action = QAction("Tutorials", self)
        tutorials_action.triggered.connect(self.show_tutorials_dialog)
        help_menu.addAction(tutorials_action)

        # Add Tutorial Editor menu item
        tutorial_editor_action = QAction("Tutorial Editor", self)
        tutorial_editor_action.triggered.connect(self.show_tutorial_editor_dialog)
        help_menu.addAction(tutorial_editor_action)

        about_action = QAction("About", self)
        about_action.triggered.connect(self.show_about_dialog)
        help_menu.addAction(about_action)

        info_action = QAction("Info", self)
        info_action.triggered.connect(self.show_info_dialog)
        help_menu.addAction(info_action)

        # Create status bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)

        # Add progress bar to status bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setFixedWidth(100)
        self.progress_bar.setVisible(False)
        self.status_bar.addPermanentWidget(self.progress_bar)

        # Add execution time label to status bar
        self.execution_time_label = QLabel()
        self.execution_time_label.setVisible(False)
        self.status_bar.addPermanentWidget(self.execution_time_label)

        # Create main widget and layout
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QVBoxLayout(main_widget)

        # Create splitter for left and right panels
        splitter = QSplitter(Qt.Orientation.Horizontal)

        # Left panel (Project and File browsers)
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)

        # Project browser section
        project_browser_group = QGroupBox("Projects")
        project_browser_layout = QVBoxLayout()

        # Project browser
        self.project_browser = QListWidget()
        # Remove the hardcoded style to allow settings to be applied
        # self.project_browser.setStyleSheet("""
        #     QListWidget {
        #         background-color: #1E1E1E;
        #         color: #D4D4D4;
        #         border: none;
        #         padding: 5px;
        #     }
        # """)
        # Set maximum height for project browser to make it more compact
        self.project_browser.setMaximumHeight(120)
        self.project_browser.currentItemChanged.connect(self.on_project_selected)
        project_browser_layout.addWidget(self.project_browser)

        # Project controls
        project_controls = QHBoxLayout()
        self.new_project_button = QPushButton("New Project")
        self.new_project_button.clicked.connect(self.create_new_project)
        self.refresh_projects_button = QPushButton("Refresh")
        self.refresh_projects_button.clicked.connect(self.refresh_projects)
        project_controls.addWidget(self.new_project_button)
        project_controls.addWidget(self.refresh_projects_button)
        project_browser_layout.addLayout(project_controls)

        project_browser_group.setLayout(project_browser_layout)
        left_layout.addWidget(project_browser_group, 1)  # Add with stretch factor of 1

        # File browser section
        file_browser_group = QGroupBox("Files")
        file_browser_layout = QVBoxLayout()

        # Replace list widget with tree widget for file browser
        self.file_browser = FileTreeWidget()
        self.file_browser.fileSelected.connect(self.on_file_selected_new)
        self.file_browser.fileStructureChanged.connect(self.on_file_structure_changed)
        file_browser_layout.addWidget(self.file_browser)

        file_browser_group.setLayout(file_browser_layout)
        left_layout.addWidget(file_browser_group, 3)  # Add with stretch factor of 3

        # Store current project and file
        self.current_project = None
        self.current_file = None

        # Right panel (Code editor and helper files)
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)

        # Tab widget for editor, helper files, and data files
        self.tab_widget = QTabWidget()

        # Editor tab
        editor_tab = QWidget()
        editor_layout = QVBoxLayout(editor_tab)
        self.code_editor = CodeEditorWithSearch(settings_manager=self.settings_manager)
        editor_layout.addWidget(self.code_editor)
        self.tab_widget.addTab(editor_tab, "Editor")

        # Helper files tab
        helpers_tab = QWidget()
        helpers_layout = QVBoxLayout(helpers_tab)

        # Helper files list and controls
        helpers_controls = QHBoxLayout()
        self.add_helper_button = QPushButton("Add Helper File")
        self.delete_helper_button = QPushButton("Delete Helper File")
        self.test_helper_button = QPushButton("Test Helper Function")
        self.save_helper_button = QPushButton("Save Helper File")
        self.load_helper_button = QPushButton("Load Helper File")
        helpers_controls.addWidget(self.add_helper_button)
        helpers_controls.addWidget(self.delete_helper_button)
        helpers_controls.addWidget(self.test_helper_button)
        helpers_controls.addWidget(self.save_helper_button)
        helpers_controls.addWidget(self.load_helper_button)

        # Helper files list
        self.helper_files_list = QListWidget()
        self.helper_files_list.setStyleSheet("""
            QListWidget {
                background-color: #000000;
                color: #FFFFFF;
                border: none;
                padding: 5px;
                font-family: 'Arial';
                font-size: 10pt;
            }
        """)
        self.helper_files_list.setFixedHeight(100)  # Set fixed height for the list

        # Helper editor
        self.helpers_editor = CodeEditorWithSearch(settings_manager=self.settings_manager)
        helpers_layout.addLayout(helpers_controls)
        helpers_layout.addWidget(self.helper_files_list)
        helpers_layout.addWidget(self.helpers_editor)

        # Add helpers tab to tab widget
        self.tab_widget.addTab(helpers_tab, "Helper Files")

        # Add code templates tab (blank)
        templates_tab = QWidget()
        templates_layout = QVBoxLayout(templates_tab)

        # Create templates manager
        self.templates_manager = TemplatesManager()

        # Create splitter for templates tab
        templates_splitter = QSplitter(Qt.Orientation.Horizontal)

        # Left side - Templates list
        templates_list_widget = QWidget()
        templates_list_layout = QVBoxLayout(templates_list_widget)
        templates_list_layout.addWidget(QLabel("Available Templates:"))

        # Templates list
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
        # Set maximum width for templates list to prevent it from taking too much space
        self.templates_list.setMaximumWidth(200)
        templates_list_layout.addWidget(self.templates_list)

        # Template controls
        templates_button_layout = QHBoxLayout()
        self.new_template_button = QPushButton("New")
        self.new_template_button.clicked.connect(self.create_new_template)
        self.insert_template_button = QPushButton("Insert")
        self.insert_template_button.clicked.connect(self.insert_template)
        self.edit_template_button = QPushButton("Edit")
        self.edit_template_button.clicked.connect(self.edit_template)

        # Add buttons to layout
        templates_button_layout.addWidget(self.new_template_button)
        templates_button_layout.addWidget(self.insert_template_button)
        templates_button_layout.addWidget(self.edit_template_button)

        # Add button layout to list layout
        templates_list_layout.addLayout(templates_button_layout)

        # Right side - Template details and preview
        templates_details_widget = QWidget()
        templates_details_layout = QVBoxLayout(templates_details_widget)

        # Template description
        templates_details_layout.addWidget(QLabel("Template Details:"))
        self.template_description_label = QLabel()
        self.template_description_label.setStyleSheet("color: yellow;")
        self.template_description_label.setWordWrap(True)
        templates_details_layout.addWidget(self.template_description_label)

        # Template code preview
        templates_details_layout.addWidget(QLabel("Code Preview:"))
        self.template_code_preview = CodeEditor(settings_manager=self.settings_manager)
        self.template_code_preview.setReadOnly(True)

        # Apply settings for template code preview without hardcoding new values
        self.settings_manager.apply_code_editor_settings(self.template_code_preview)
        templates_details_layout.addWidget(self.template_code_preview)

        # Add widgets to splitter
        templates_splitter.addWidget(templates_list_widget)
        templates_splitter.addWidget(templates_details_widget)

        # Set initial splitter sizes
        templates_splitter.setSizes([100, 500])

        # Add splitter to layout
        templates_layout.addWidget(templates_splitter)

        # Add templates tab to tab widget
        self.tab_widget.addTab(templates_tab, "Code Templates")

        # Load templates into list
        self.load_templates()

        # Connect helper files list selection to load helper file
        self.helper_files_list.currentItemChanged.connect(self.load_helper_file)

        # Apply settings to helper editor without hardcoding values
        self.settings_manager.apply_helper_editor_settings(self.helpers_editor)

        # Setup context menu for code editor
        self.code_editor.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.code_editor.customContextMenuRequested.connect(self.show_code_editor_context_menu)

        # Add data files tab
        data_files_tab = QWidget()
        data_files_layout = QVBoxLayout(data_files_tab)

        # Create splitter for list and preview
        data_splitter = QSplitter(Qt.Orientation.Horizontal)

        # Left panel - data files list
        data_list_widget = QWidget()
        data_list_layout = QVBoxLayout(data_list_widget)

        # Add data files list
        data_list_layout.addWidget(QLabel("Available Data Files:"))
        self.data_files_list = QListWidget()
        self.data_files_list.currentItemChanged.connect(self.on_data_file_selected)
        self.data_files_list.setStyleSheet("""
            QListWidget {
                background-color: #000000;
                color: #FFFFFF;
                border: none;
                padding: 5px;
                font-family: 'Arial';
                font-size: 10pt;
            }
        """)
        data_list_layout.addWidget(self.data_files_list)

        # Add button to load custom data file
        data_button_layout = QHBoxLayout()
        self.load_data_file_button = QPushButton("Load External File")
        self.load_data_file_button.clicked.connect(self.load_external_data_file)
        self.save_to_data_dir_button = QPushButton("Save External File")
        self.save_to_data_dir_button.clicked.connect(self.save_to_data_directory)
        self.save_to_data_dir_button.setEnabled(False)  # Initially disabled
        data_button_layout.addWidget(self.load_data_file_button)
        data_button_layout.addWidget(self.save_to_data_dir_button)
        data_list_layout.addLayout(data_button_layout)

        # Add button to refresh data files list
        self.refresh_data_button = QPushButton("Refresh Data Files")
        self.refresh_data_button.clicked.connect(self.refresh_data_files)
        data_list_layout.addWidget(self.refresh_data_button)

        # Add panel to splitter
        data_splitter.addWidget(data_list_widget)

        # Right panel - data preview
        data_preview_panel = QWidget()
        data_preview_layout = QVBoxLayout(data_preview_panel)

        # Data file info
        self.data_file_info_layout = QVBoxLayout()
        self.data_file_info_label = QLabel("No file selected")
        self.data_file_info_label.setStyleSheet("color: yellow;")
        self.data_file_info_layout.addWidget(self.data_file_info_label)
        data_preview_layout.addLayout(self.data_file_info_layout)

        # Data preview
        data_preview_layout.addWidget(QLabel("Data Preview:"))
        self.data_preview_text = QTextEdit()
        self.data_preview_text.setReadOnly(True)
        self.data_preview_text.setStyleSheet("""
            QTextEdit {
                background-color: #000066;
                color: yellow;
                border: none;
                padding: 5px;
            }
        """)
        data_preview_layout.addWidget(self.data_preview_text)

        # Add insert code button
        self.insert_data_code_button = QPushButton("Insert Data Loading Code")
        self.insert_data_code_button.clicked.connect(self.insert_data_loading_code)
        self.insert_data_code_button.setEnabled(False) # Initially disabled
        data_preview_layout.addWidget(self.insert_data_code_button)

        # Add preview panel to splitter
        data_splitter.addWidget(data_preview_panel)

        # Set initial splitter sizes
        data_splitter.setSizes([300, 700])

        # Add splitter to layout
        data_files_layout.addWidget(data_splitter)

        # Add data files tab to tab widget
        self.tab_widget.addTab(data_files_tab, "Data Files")

        # Add Console tab using the new ConsoleWidget
        self.console_widget = ConsoleWidget(self)
        self.tab_widget.addTab(self.console_widget, "Console")

        # Add Debug tab (with DebugPanel implementation)
        debug_tab = QWidget()
        debug_layout = QVBoxLayout(debug_tab)

        # Create and add the debug panel
        self.debug_panel = DebugPanel(settings_manager=self.settings_manager)
        debug_layout.addWidget(self.debug_panel)

        # Add Debug tab to tab widget
        self.tab_widget.addTab(debug_tab, "Debug")

        # Add SCAT analysis tab
        self.scat_widget = SCATAnalysisWidget(self)
        self.tab_widget.addTab(self.scat_widget, "Analysis")

        # Store the currently selected data file
        self.current_data_file = None

        right_layout.addWidget(self.tab_widget)

        # Add panels to splitter
        splitter.addWidget(left_panel)
        splitter.addWidget(right_panel)

        # Set initial splitter sizes
        splitter.setSizes([400, 800])

        # Add splitter to main layout
        main_layout.addWidget(splitter)

        # Create terminal panel (hidden by default)
        self.terminal_widget = TerminalWidget()
        self.terminal_widget.setVisible(False)
        self.terminal_widget.close_btn.clicked.connect(self.toggle_terminal)
        self.terminal_widget.processFinished.connect(self.on_terminal_finished)

        # Add the terminal widget to the main layout
        main_layout.addWidget(self.terminal_widget)

        # Create bottom bar with buttons
        bottom_bar = QHBoxLayout()
        self.run_button = QPushButton("Run Code")
        self.run_in_terminal_button = QPushButton("Run in Terminal")
        self.save_button = QPushButton("Save File")
        self.save_as_button = QPushButton("Save As...")
        bottom_bar.addWidget(self.run_button)
        bottom_bar.addWidget(self.run_in_terminal_button)
        bottom_bar.addWidget(self.save_button)
        bottom_bar.addWidget(self.save_as_button)

        # Add bottom bar to main layout
        main_layout.addLayout(bottom_bar)

        # Set up syntax highlighters (handle CodeEditorWithSearch wrapper)
        if hasattr(self.code_editor, 'editor'):
            self.highlighter = RubySyntaxHighlighter(self.code_editor.editor.document(), self.settings_manager)
        else:
            self.highlighter = RubySyntaxHighlighter(self.code_editor.document(), self.settings_manager)

        if hasattr(self.helpers_editor, 'editor'):
            self.helpers_highlighter = RubySyntaxHighlighter(self.helpers_editor.editor.document(), self.settings_manager)
        else:
            self.helpers_highlighter = RubySyntaxHighlighter(self.helpers_editor.document(), self.settings_manager)

        self.templates_highlighter = RubySyntaxHighlighter(self.template_code_preview.document(), self.settings_manager)

        # Connect signals
        self.run_button.clicked.connect(self.run_current_file)
        self.run_in_terminal_button.clicked.connect(self.run_in_terminal)
        self.save_button.clicked.connect(self.save_current_file)
        self.save_as_button.clicked.connect(self.save_file_as)
        self.add_helper_button.clicked.connect(self.add_helper_file)
        self.delete_helper_button.clicked.connect(self.delete_helper_file)
        self.test_helper_button.clicked.connect(self.test_helper_function)
        self.save_helper_button.clicked.connect(self.save_current_helper_file)
        self.load_helper_button.clicked.connect(self.load_shared_helper_file)
        self.helper_files_list.currentItemChanged.connect(self.load_helper_file)

        # Connect tab widget signals
        self.tab_widget.currentChanged.connect(self.handle_tab_change)

        # Initialize project browser
        self.refresh_projects()

        # Initialize search dialogs
        self.find_replace_dialog = None
        self.global_search_dialog = None

        # Use a timer to apply settings after the UI is fully shown
        # This ensures all components are completely initialized
        QTimer.singleShot(100, self.delayed_apply_settings)

    def delayed_apply_settings(self):
        """Apply settings after a slight delay to ensure UI is fully initialized."""
        self.apply_settings()

        # Apply direct styling to project browser as a fallback
        file_browser_settings = self.settings_manager.get_file_browser_settings()
        self.project_browser.setStyleSheet(f"""
            QListWidget {{
                color: {file_browser_settings["text_color"]};
                background-color: {file_browser_settings["background_color"]};
                border: none;
                padding: 5px;
                font-family: '{file_browser_settings["font_family"]}';
                font-size: {file_browser_settings["font_size"]}pt;
            }}
        """)

        print("Settings applied with delay")

    def on_project_selected(self, current, previous):
        """Handle project selection in the project browser."""
        if current is None:
            return

        # Get the selected project name
        project_name = current.text()
        self.current_project = project_name

        # Update status bar
        self.status_bar.showMessage(f"Project: {project_name}")

        # Set the root path for the file browser to the selected project directory
        project_path = os.path.join("projects", project_name)
        self.file_browser.set_root_path(project_path)

        # Refresh helper files for the selected project
        self.refresh_helper_files()

    def on_file_selected_new(self, file_path):
        """Handle file selection in the file tree browser."""
        # Extract the filename from the path
        self.current_file = os.path.basename(file_path)

        # Load the file content
        self.load_file_from_path(file_path)

    def on_file_structure_changed(self):
        """Handle file structure changes (add/delete/rename)."""
        # If we have a current project, refresh the file browser
        if self.current_project:
            project_path = os.path.join("projects", self.current_project)
            self.file_browser.refresh()

    def load_file_from_path(self, file_path):
        """Load a file into the editor from its full path."""
        try:
            # Only process files that exist and we can edit
            if not os.path.isfile(file_path):
                return

            with open(file_path, 'r') as f:
                self.code_editor.setPlainText(f.read())

            # Update tab title with filename
            self.tab_widget.setTabText(0, os.path.basename(file_path))

            # Update status bar
            self.status_bar.showMessage(f"Project: {self.current_project} | File: {self.current_file}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load file: {str(e)}")

    def create_new_project(self):
        """Create a new project folder."""
        # Get project name from user
        name, ok = QInputDialog.getText(
            self,
            "New Project",
            "Enter project name:",
            QLineEdit.EchoMode.Normal
        )

        if not ok or not name:
            return

        # Create project directory
        project_path = os.path.join("projects", name)
        try:
            os.makedirs(project_path, exist_ok=True)

            # Create helpers directory
            helpers_dir = os.path.join(project_path, "helpers")
            os.makedirs(helpers_dir, exist_ok=True)

            # Refresh project list
            self.refresh_projects()
            # Select the new project
            for i in range(self.project_browser.count()):
                if self.project_browser.item(i).text() == name:
                    self.project_browser.setCurrentRow(i)
                    break
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to create project: {str(e)}")

    def create_new_file(self):
        """Create a new file in the current project."""
        if not self.current_project:
            QMessageBox.warning(self, "Warning", "Please select a project first")
            return

        # Get the project path
        project_path = os.path.join("projects", self.current_project)

        # Use the file browser's create file functionality
        self.file_browser.create_new_file(parent_dir=project_path)

    def delete_file(self):
        """Delete the selected file."""
        # Use the file browser's delete functionality
        self.file_browser.delete_selected()

    def run_current_file(self):
        """Run the current file and display output."""
        if not self.current_project or not self.current_file:
            QMessageBox.warning(self, "Warning", "No file selected to run")
            return

        # Save the file first
        self.save_current_file()

        # Get the file path
        project_path = os.path.join("projects", self.current_project)
        file_path = os.path.join(project_path, self.current_file)

        # Check if code contains input() calls - if so, use interactive execution
        code_content = self.code_editor.toPlainText().strip()
        if self.code_needs_input(code_content):
            self.run_interactive_code(file_path)
            return

        # Disable run button and show progress
        self.run_button.setEnabled(False)
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 0)  # Indeterminate progress
        self.execution_time_label.setVisible(True)
        self.status_bar.showMessage("Running code...")

        # Add debug message if debug is enabled
        if hasattr(self, 'debug_panel') and self.debug_panel.is_debug_enabled():
            self.debug_panel.add_debug_message(f"Running file: {self.current_file}", "info")
            self.debug_panel.add_timing_marker("Execution started")

        try:
            # Create a temporary directory for output capture
            with tempfile.TemporaryDirectory() as temp_dir:
                out_file = os.path.join(temp_dir, "output.txt")

                # Start timing execution
                start_time = time.time()

                # Run the Ruby file and capture output
                result = os.system(f"ruby \"{file_path}\" > \"{out_file}\" 2>&1")

                # Calculate execution time
                execution_time = time.time() - start_time

                # Read output
                with open(out_file, 'r') as f:
                    output = f.read()

                # Update execution time display
                self.execution_time_label.setText(f"Execution time: {execution_time:.2f}s")

                # Update console tab with output using the new console widget
                self.console_widget.display_output(output, execution_time)

                # Log result to debug panel if enabled
                if hasattr(self, 'debug_panel') and self.debug_panel.is_debug_enabled():
                    self.debug_panel.add_timing_marker("Execution completed")
                    self.debug_panel.add_debug_message(f"Execution completed in {execution_time:.4f} seconds", "important")
                    if result == 0:
                        self.debug_panel.add_debug_message("Program executed successfully", "info")
                        # Parse output for possible variable values
                        for line in output.splitlines():
                            if '=' in line and not '=>' in line:  # Basic variable detection
                                self.debug_panel.add_debug_message(line.strip(), "debug")
                    else:
                        self.debug_panel.add_debug_message("Program execution failed", "error")
                        self.debug_panel.add_debug_message(output, "error")

                # Switch to console tab
                for i in range(self.tab_widget.count()):
                    if self.tab_widget.tabText(i) == "Console":
                        self.tab_widget.setCurrentIndex(i)
                        break

                # Update status based on result
                if result == 0:
                    self.status_bar.showMessage("Code executed successfully", 3000)
                else:
                    self.status_bar.showMessage("Code execution failed", 3000)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to run file: {str(e)}")

            # Log error to debug panel if enabled
            if hasattr(self, 'debug_panel') and self.debug_panel.is_debug_enabled():
                self.debug_panel.add_debug_message(f"Error running file: {str(e)}", "error")
                self.debug_panel.add_debug_message(traceback.format_exc(), "detail")
        finally:
            # Reset UI state
            self.run_button.setEnabled(True)
            self.progress_bar.setVisible(False)
            self.execution_time_label.setVisible(False)

    def save_current_file(self):
        """Save the current file."""
        if not self.current_project or not self.current_file:
            QMessageBox.warning(self, "Warning", "No file selected to save")
            return

        project_path = os.path.join("projects", self.current_project)
        file_path = os.path.join(project_path, self.current_file)

        try:
            with open(file_path, 'w') as f:
                f.write(self.code_editor.toPlainText())
            self.status_bar.showMessage(f"File saved: {file_path}", 3000)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save file: {str(e)}")

    def save_file_as(self):
        """Save the current file with a new name."""
        if not self.current_project:
            QMessageBox.warning(self, "Warning", "Please select a project first")
            return

        # Get file name from user
        project_path = os.path.join("projects", self.current_project)
        name, ok = QInputDialog.getText(
            self,
            "Save As",
            "Enter file name:",
            QLineEdit.EchoMode.Normal,
            self.current_file if self.current_file else "new_file.rb"
        )

        if not ok or not name:
            return

        file_path = os.path.join(project_path, name)

        # Check if file already exists
        if os.path.exists(file_path) and name != self.current_file:
            reply = QMessageBox.question(
                self,
                "File Exists",
                f"File {name} already exists. Overwrite?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
            if reply != QMessageBox.StandardButton.Yes:
                return

        try:
            # Save the file
            with open(file_path, 'w') as f:
                f.write(self.code_editor.toPlainText())

            # Update current file name
            self.current_file = name

            # Update tab title
            self.tab_widget.setTabText(0, name)

            # Refresh file browser to show new file
            self.file_browser.refresh()

            # Update status bar
            self.status_bar.showMessage(f"File saved as: {file_path}", 3000)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save file: {str(e)}")

    def show_settings_dialog(self):
        """Show the settings dialog and apply changes if accepted."""
        dialog = SettingsDialog(self)
        dialog.set_settings(self.settings_manager.settings)

        if dialog.exec() == QDialog.DialogCode.Accepted:
            new_settings = dialog.get_settings()
            self.settings_manager.settings = new_settings
            self.settings_manager.save_settings()

            # Update syntax highlighting colors
            if "syntax_highlighting" in new_settings:
                self.settings_manager.update_highlighting_colors(new_settings["syntax_highlighting"])

            # Apply all settings
            self.apply_settings()

            # Force rehighlighting of all editors
            if hasattr(self, 'highlighter'):
                self.highlighter.update_highlighting_rules()
                self.highlighter.rehighlight()
            if hasattr(self, 'helpers_highlighter'):
                self.helpers_highlighter.update_highlighting_rules()
                self.helpers_highlighter.rehighlight()
            if hasattr(self, 'templates_highlighter'):
                self.templates_highlighter.update_highlighting_rules()
                self.templates_highlighter.rehighlight()

    def apply_settings(self):
        """Apply current settings to the UI."""
        settings = self.settings_manager.settings

        # Apply code editor settings (handle CodeEditorWithSearch wrapper)
        if hasattr(self.code_editor, 'editor'):
            # CodeEditorWithSearch wrapper
            self.settings_manager.apply_code_editor_settings(self.code_editor.editor)
            self.code_editor.editor.update_line_number_area_width(0)
        else:
            # Regular CodeEditor
            self.settings_manager.apply_code_editor_settings(self.code_editor)
            self.code_editor.update_line_number_area_width(0)

        # Apply helper editor settings (handle CodeEditorWithSearch wrapper)
        if hasattr(self.helpers_editor, 'editor'):
            # CodeEditorWithSearch wrapper
            self.settings_manager.apply_helper_editor_settings(self.helpers_editor.editor)
            self.helpers_editor.editor.update_line_number_area_width(0)
        else:
            # Regular CodeEditor
            self.settings_manager.apply_helper_editor_settings(self.helpers_editor)
            self.helpers_editor.update_line_number_area_width(0)

        # Apply data files settings
        self.settings_manager.apply_data_files_settings(self.data_preview_text)
        self.data_file_info_label.setStyleSheet(f"color: {settings['data_files']['text_color']};")

        # Set standardized appearance for file lists in tabs - not affected by settings
        standard_list_style = """
            QListWidget {
                background-color: #000000;
                color: #FFFFFF;
                border: none;
                padding: 5px;
                font-family: 'Arial';
                font-size: 10pt;
            }
        """
        self.templates_list.setStyleSheet(standard_list_style)
        self.helper_files_list.setStyleSheet(standard_list_style)
        self.data_files_list.setStyleSheet(standard_list_style)

        # Apply file browser settings LAST to ensure they're not overridden
        # This is critical for settings to show correctly on startup
        self.settings_manager.apply_file_browser_settings(self.project_browser)
        self.settings_manager.apply_file_browser_settings(self.file_browser)

        # Force rehighlighting of all editors to apply saved settings
        if hasattr(self, 'highlighter'):
            self.highlighter.update_highlighting_rules()
            self.highlighter.rehighlight()
        if hasattr(self, 'helpers_highlighter'):
            self.helpers_highlighter.update_highlighting_rules()
            self.helpers_highlighter.rehighlight()
        if hasattr(self, 'templates_highlighter'):
            self.templates_highlighter.update_highlighting_rules()
            self.templates_highlighter.rehighlight()

    def add_helper_file(self):
        """Add a new helper file."""
        if not self.current_project:
            QMessageBox.warning(self, "Warning", "Please select a project first")
            return

        # Get filename from user
        filename, ok = QInputDialog.getText(
            self,
            "Add Helper File",
            "Enter filename (e.g., helpers.rb):",
            QLineEdit.EchoMode.Normal,
            "helpers.rb"
        )

        if ok and filename:
            if not filename.endswith('.rb'):
                filename += '.rb'

            # Create template content
            template = '''# Ruby helper functions
# This file contains helper methods for your Ruby projects

# Example helper method
def example_method(arg1, arg2=nil)
  # Your code here
  puts "Example method called with #{arg1} and #{arg2}"
end

# Add more helper methods below
'''

            # Save the helper file with the current project path
            project_path = os.path.join("projects", self.current_project)
            if self.helper_manager.save_helper_file(filename, template, project_path):
                # Refresh the helper files list
                self.refresh_helper_files()
                QMessageBox.information(self, "Success", f"Helper file {filename} created successfully")
            else:
                QMessageBox.critical(self, "Error", "Failed to create helper file")

    # Terminal methods
    def toggle_terminal(self):
        """Show or hide the terminal panel."""
        if self.terminal_widget.isVisible():
            self.terminal_widget.setVisible(False)
        else:
            self.terminal_widget.setVisible(True)
            # Start terminal if it's not running
            if not self.terminal_widget.is_running:
                self.start_terminal()
            # Focus on input
            self.terminal_widget.input.setFocus()

    def start_terminal(self):
        """Start the terminal with the current project directory."""
        # Get current project path if available
        if self.current_project:
            working_dir = os.path.join(os.getcwd(), "projects", self.current_project)
        else:
            working_dir = os.getcwd()

        # Start the terminal
        self.terminal_widget.start(working_dir)
        self.status_bar.showMessage(f"Terminal started", 3000)

    def on_terminal_finished(self, exit_code, message):
        """Handle terminal process finishing."""
        self.status_bar.showMessage(message, 3000)

    def run_in_terminal(self):
        """Run the current file in the embedded terminal."""
        if not self.current_project or not self.current_file:
            QMessageBox.warning(self, "Warning", "No file selected to run")
            return

        # Save the file first
        self.save_current_file()

        # Get the file path - for the terminal, we only need the filename
        # since we're already in the project directory
        file_path = self.current_file

        # Make sure terminal is visible
        was_hidden = not self.terminal_widget.isVisible()
        self.terminal_widget.setVisible(True)

        # Get the current shell type to determine how to run the Ruby script
        current_shell = self.terminal_widget.shell_selector.currentText()

        # If terminal was hidden, we need to give it time to start
        if was_hidden:
            # Start the terminal with the project directory
            if self.current_project:
                working_dir = os.path.join(os.getcwd(), "projects", self.current_project)
            else:
                working_dir = os.getcwd()

            self.terminal_widget.start(working_dir)
            # Process events to update UI
            QApplication.processEvents()
            # Give the terminal time to fully initialize

            # Use appropriate command based on shell type
            if current_shell == "ruby":
                # For Ruby IRB, use load command
                QTimer.singleShot(500, lambda: self.terminal_widget.run_command(f"load '{file_path}'"))
            else:
                # For other shells, use the ruby interpreter
                QTimer.singleShot(500, lambda: self.terminal_widget.run_command(f"ruby \"{file_path}\""))
        else:
            # Terminal is already running
            if current_shell == "ruby":
                # For Ruby IRB, use load command
                self.terminal_widget.run_command(f"load '{file_path}'")
            else:
                # For other shells, use the ruby interpreter
                self.terminal_widget.run_command(f"ruby \"{file_path}\"")

        # Focus on terminal input
        self.terminal_widget.input.setFocus()

    def code_needs_input(self, code_content):
        """Check if the Ruby code contains input calls that would require user interaction."""
        import re

        # Remove comments and strings to avoid false positives
        # Remove single-line comments (# comment)
        code_without_comments = re.sub(r'#.*$', '', code_content, flags=re.MULTILINE)

        # Remove string literals (both single and double quotes)
        # This is a simplified approach - doesn't handle escaped quotes perfectly
        code_without_strings = re.sub(r'["\'].*?["\']', '', code_without_comments, flags=re.DOTALL)

        # Look for Ruby input method calls
        # This regex looks for gets, readline, or STDIN.gets with optional whitespace and parameters
        input_patterns = [
            r'\bgets\b',           # gets method
            r'\breadline\b',       # readline method
            r'\bSTDIN\.gets\b',    # STDIN.gets method
            r'\bSTDIN\.readline\b' # STDIN.readline method
        ]

        # Check for any input patterns in the cleaned code
        for pattern in input_patterns:
            if re.search(pattern, code_without_strings):
                return True

        return False

    def run_interactive_code(self, file_path):
        """Run Ruby code that requires user input using the interactive console."""

        # Check if debug is enabled
        debug_enabled = hasattr(self, 'debug_panel') and self.debug_panel.is_debug_enabled()

        if debug_enabled:
            # Log debug start
            self.debug_panel.add_debug_message(f"Running interactive file: {self.current_file}", "important")
            self.debug_panel.add_timing_marker("Interactive code execution started")

        # Disable run button and show progress
        self.run_button.setEnabled(False)
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 0)  # Indeterminate progress
        self.execution_time_label.setVisible(True)
        self.status_bar.showMessage("Running interactive code...")

        # Connect to console completion signal
        self.console_widget.executionFinished.connect(self.on_interactive_execution_finished)

        # Start interactive execution in console
        self.console_widget.run_interactive_code(file_path)

        # Switch to console tab to show the interactive execution
        console_tab_index = self.tab_widget.indexOf(self.console_widget)
        self.tab_widget.setCurrentIndex(console_tab_index)

    def on_interactive_execution_finished(self, exit_code, output, execution_time):
        """Handle completion of interactive Ruby code execution."""
        # Disconnect the signal to avoid multiple connections
        self.console_widget.executionFinished.disconnect(self.on_interactive_execution_finished)

        # Check if debug is enabled
        debug_enabled = hasattr(self, 'debug_panel') and self.debug_panel.is_debug_enabled()

        # Log information based on execution result
        if exit_code == 0:
            # Successful execution
            if debug_enabled:
                # Log successful execution in debug tab
                self.debug_panel.add_debug_message(f"Interactive execution completed in {execution_time:.4f} seconds", "info")
                self.debug_panel.add_timing_marker("Interactive code execution completed")

                # Also log output in debug console
                self.debug_panel.add_debug_message("Output:", "important")
                for line in output.splitlines():
                    self.debug_panel.add_debug_message(line, "debug")

            # Update status message
            self.status_bar.showMessage("Interactive code executed successfully", 3000)
        else:
            # Error execution
            if debug_enabled:
                # Log error in debug console
                self.debug_panel.add_debug_message("Error running interactive file:", "error")
                for line in output.splitlines():
                    self.debug_panel.add_debug_message(line, "error")
                self.debug_panel.add_timing_marker("Interactive code execution failed")

            # Update status message
            self.status_bar.showMessage("Interactive code execution failed", 3000)

        # Update execution time display
        self.execution_time_label.setText(f"Execution time: {execution_time:.2f}s")

        # Reset UI state
        self.run_button.setEnabled(True)
        self.progress_bar.setVisible(False)
        self.execution_time_label.setVisible(False)

    def indent_text(self):
        """Indent the selected text by 4 spaces."""
        # Get the active editor based on current tab
        current_tab = self.tab_widget.currentIndex()
        if current_tab == 0:
            editor = self.code_editor
        elif current_tab == 1:
            editor = self.helpers_editor
        elif current_tab == 2:
            # Check if we're in template editor and it's not read-only
            if hasattr(self, 'template_code_preview') and not self.template_code_preview.isReadOnly():
                editor = self.template_code_preview
            else:
                return  # Template editor is read-only or not available
        else:
            return  # Not in an editor tab

        cursor = editor.textCursor()
        if cursor.hasSelection():
            # Get the start and end positions
            start = cursor.selectionStart()
            end = cursor.selectionEnd()

            # Get the start and end blocks
            cursor.setPosition(start)
            start_block = cursor.blockNumber()
            cursor.setPosition(end)
            end_block = cursor.blockNumber()

            # Start an edit block to make this a single undo action
            cursor.beginEditBlock()

            # Go through each line in the selection from top to bottom
            for line_num in range(start_block, end_block + 1):
                # Get the block for this line
                block = editor.document().findBlockByNumber(line_num)
                if not block.isValid():
                    continue

                # Create cursor for this block
                line_cursor = QTextCursor(block)
                line_cursor.movePosition(QTextCursor.MoveOperation.StartOfBlock)

                # Insert 4 spaces at the beginning of the line
                line_cursor.insertText("    ")

            # End the edit block
            cursor.endEditBlock()
        else:
            # If no selection, just insert 4 spaces at cursor position
            cursor.insertText("    ")

    def dedent_text(self):
        """Dedent the selected text by 4 spaces."""
        # Get the active editor based on current tab
        current_tab = self.tab_widget.currentIndex()
        if current_tab == 0:
            editor = self.code_editor
        elif current_tab == 1:
            editor = self.helpers_editor
        elif current_tab == 2:
            # Check if we're in template editor and it's not read-only
            if hasattr(self, 'template_code_preview') and not self.template_code_preview.isReadOnly():
                editor = self.template_code_preview
            else:
                return  # Template editor is read-only or not available
        else:
            return  # Not in an editor tab

        cursor = editor.textCursor()
        if cursor.hasSelection():
            # Get the start and end positions
            start = cursor.selectionStart()
            end = cursor.selectionEnd()

            # Get the start and end blocks
            cursor.setPosition(start)
            start_block = cursor.blockNumber()
            cursor.setPosition(end)
            end_block = cursor.blockNumber()

            # Start an edit block to make this a single undo action
            cursor.beginEditBlock()

            # Go through each line in the selection from bottom to top
            # This prevents position shifts from affecting subsequent lines
            for line_num in range(end_block, start_block - 1, -1):
                # Get the block for this line
                block = editor.document().findBlockByNumber(line_num)
                if not block.isValid():
                    continue

                # Create cursor for this block
                line_cursor = QTextCursor(block)
                line_cursor.movePosition(QTextCursor.MoveOperation.StartOfBlock)

                # Check if the line starts with spaces
                line_text = block.text()
                spaces_to_remove = min(4, len(line_text) - len(line_text.lstrip(' ')))

                if spaces_to_remove > 0:
                    # Select the spaces to remove
                    line_cursor.movePosition(QTextCursor.MoveOperation.Right,
                                            QTextCursor.MoveMode.KeepAnchor,
                                            spaces_to_remove)
                    # Remove them
                    line_cursor.removeSelectedText()

            # End the edit block
            cursor.endEditBlock()
        else:
            # If no selection, dedent current line
            cursor.movePosition(QTextCursor.MoveOperation.StartOfLine)

            # Get line text and check for leading spaces
            line_text = cursor.block().text()
            spaces_to_remove = min(4, len(line_text) - len(line_text.lstrip(' ')))

            if spaces_to_remove > 0:
                # Select the spaces to remove
                cursor.movePosition(QTextCursor.MoveOperation.Right,
                                  QTextCursor.MoveMode.KeepAnchor,
                                  spaces_to_remove)
                # Remove them
                cursor.removeSelectedText()

    def show_welcome_dialog(self):
        """Show welcome dialog for first-time users."""
        welcome_text = """
        <h2>Welcome to RIDE - Ruby Integrated Development Environment</h2>
        <p>This application helps you develop Ruby programs with a modern editor interface.</p>

        <h3>Getting Started:</h3>
        <ol>
            <li>Create a new project or select an existing one</li>
            <li>Create or open Ruby files in your project</li>
            <li>Write your code in the editor</li>
            <li>Click "Run Code" to execute your program</li>
            <li>Use the terminal for more advanced operations</li>
        </ol>

        <h3>Features:</h3>
        <ul>
            <li>Syntax highlighting for better code readability</li>
            <li>Integrated terminal for running commands</li>
            <li>Project-based file organization</li>
            <li>Code templates for common patterns</li>
            <li>Run Ruby files with output capture</li>
        </ul>

        <p>Click "OK" to start coding!</p>
        """

        msg = QMessageBox()
        msg.setWindowTitle("Welcome")
        msg.setTextFormat(Qt.TextFormat.RichText)
        msg.setText(welcome_text)
        msg.exec()

    def show_about_dialog(self):
        """Show the About dialog."""
        about_text = """
        <h2>RIDE - Ruby Integrated Development Environment</h2>
        <p>Version 1.0</p>
        <p>A lightweight editor for Ruby development.</p>
        <p>© 2024</p>
        """

        msg = QMessageBox()
        msg.setWindowTitle("About")
        msg.setTextFormat(Qt.TextFormat.RichText)
        msg.setText(about_text)

        # Add app icon to the About dialog
        icon = QPixmap("Ride.png")
        msg.setIconPixmap(icon.scaled(64, 64, Qt.AspectRatioMode.KeepAspectRatio))

        msg.exec()

    def show_info_dialog(self):
        """Show the Info dialog with README.md contents."""
        try:
            with open("README.md", "r") as f:
                readme_content = f.read()
        except FileNotFoundError:
            readme_content = "README.md file not found."

        dialog = QDialog(self)
        dialog.setWindowTitle("Info")
        dialog.setMinimumSize(600, 400)

        layout = QVBoxLayout(dialog)

        text_edit = QTextEdit()
        text_edit.setReadOnly(True)
        text_edit.setPlainText(readme_content)
        layout.addWidget(text_edit)

        close_button = QPushButton("Close")
        close_button.clicked.connect(dialog.accept)
        layout.addWidget(close_button)

        dialog.exec()

    def show_tutorials_dialog(self):
        """Show the tutorials dialog with a list of available tutorials."""
        from tutorial_dialog import TutorialDialog
        from tutorial_manager import TutorialManager

        # Create tutorial selection dialog
        dialog = QDialog(self)
        dialog.setWindowTitle("Available Tutorials")
        dialog.setMinimumWidth(500)
        dialog.setMinimumHeight(300)

        layout = QVBoxLayout(dialog)

        # Add title and instructions
        title_label = QLabel("RIDE Tutorials")
        title_label.setStyleSheet("font-size: 16px; font-weight: bold;")
        layout.addWidget(title_label)

        instructions_label = QLabel("Select a tutorial to begin:")
        layout.addWidget(instructions_label)

        # Get available tutorials
        tutorial_manager = TutorialManager()
        tutorials = tutorial_manager.load_tutorials()

        # Create list widget for tutorials
        tutorial_list = QListWidget()
        for tutorial_id, tutorial_data in tutorials.items():
            title = tutorial_data.get("title", tutorial_id)
            description = tutorial_data.get("description", "")
            difficulty = tutorial_data.get("difficulty", "")

            display_text = title
            if difficulty:
                display_text += f" ({difficulty})"

            item = QListWidgetItem(display_text)
            item.setData(Qt.ItemDataRole.UserRole, tutorial_id)
            if description:
                item.setToolTip(description)
            tutorial_list.addItem(item)

        layout.addWidget(tutorial_list)

        # Add buttons
        button_layout = QHBoxLayout()
        start_button = QPushButton("Start Tutorial")
        cancel_button = QPushButton("Cancel")

        button_layout.addWidget(start_button)
        button_layout.addWidget(cancel_button)
        layout.addLayout(button_layout)

        # Connect buttons
        cancel_button.clicked.connect(dialog.reject)

        # Function to start selected tutorial
        def start_selected_tutorial():
            selected_items = tutorial_list.selectedItems()
            if selected_items:
                tutorial_id = selected_items[0].data(Qt.ItemDataRole.UserRole)
                dialog.accept()

                # Create and show the tutorial dialog
                tutorial_dialog = TutorialDialog(self)
                tutorial_dialog.start_tutorial(tutorial_id)

        start_button.clicked.connect(start_selected_tutorial)

        # Set default selection if available
        if tutorial_list.count() > 0:
            tutorial_list.setCurrentRow(0)

        # Show the dialog
        dialog.exec()

    def show_tutorial_editor_dialog(self):
        """Show the tutorial editor dialog."""
        from tutorial_editor_dialog import TutorialEditorDialog

        # Initialize the tutorial editor dialog
        dialog = TutorialEditorDialog(self)
        dialog.setWindowTitle("Ruby Tutorial Editor")
        dialog.exec()

    def delete_helper_file(self):
        """Delete the selected helper file."""
        current_item = self.helper_files_list.currentItem()
        if not current_item:
            QMessageBox.warning(self, "Warning", "No helper file selected")
            return

        file_path = current_item.data(Qt.ItemDataRole.UserRole)
        file_name = current_item.text()

        # Confirm deletion
        reply = QMessageBox.question(
            self,
            "Confirm Deletion",
            f"Are you sure you want to delete '{file_name}'?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if reply == QMessageBox.StandardButton.Yes:
            # Delete the file
            if self.helper_manager.delete_helper_file(file_path):
                # Remove from list
                row = self.helper_files_list.row(current_item)
                self.helper_files_list.takeItem(row)

                # Clear editor if the current file was deleted
                self.helpers_editor.setPlainText("")

                QMessageBox.information(self, "Success", f"Helper file '{file_name}' deleted successfully")
            else:
                QMessageBox.critical(self, "Error", f"Failed to delete helper file '{file_name}'")

    def test_helper_function(self):
        """Test a function from the current helper file."""
        current_item = self.helper_files_list.currentItem()
        if not current_item:
            QMessageBox.warning(self, "Warning", "No helper file selected")
            return

        file_path = current_item.data(Qt.ItemDataRole.UserRole)

        # Get function name
        function_name, ok = QInputDialog.getText(
            self,
            "Test Helper Function",
            "Enter function name to test:",
            QLineEdit.EchoMode.Normal
        )

        if not ok or not function_name:
            return

        # Get function arguments
        arguments, ok = QInputDialog.getText(
            self,
            "Test Helper Function",
            "Enter function arguments (e.g., 42, 'hello', x: 10):",
            QLineEdit.EchoMode.Normal
        )

        if not ok:
            return

        # Run the test
        result, error = self.helper_manager.test_helper_function(file_path, function_name, arguments)

        # Show results
        if error:
            QMessageBox.critical(
                self,
                "Function Test Error",
                f"Error running function {function_name}:\n\n{error}"
            )
        else:
            QMessageBox.information(
                self,
                "Function Test Result",
                f"Result of {function_name}({arguments}):\n\n{result}"
            )

    def save_current_helper_file(self):
        """Save the current helper file."""
        current_item = self.helper_files_list.currentItem()
        if not current_item:
            QMessageBox.warning(self, "Warning", "No helper file selected")
            return

        file_path = current_item.data(Qt.ItemDataRole.UserRole)

        try:
            # Save the current content
            with open(file_path, 'w') as f:
                f.write(self.helpers_editor.toPlainText())

            QMessageBox.information(self, "Success", "Helper file saved successfully")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save helper file: {str(e)}")

    def load_shared_helper_file(self):
        """Load a helper file and assign it to the current problem."""
        if not self.current_project:
            QMessageBox.warning(self, "Warning", "No project selected")
            return

        # Get shared helper files
        shared_helpers = self.helper_manager.get_shared_helper_files()

        if not shared_helpers:
            QMessageBox.information(self, "Info", "No shared helper files available")
            return

        # Create a dialog to display the list of shared helper files
        dialog = QDialog(self)
        dialog.setWindowTitle("Load Shared Helper File")
        dialog.setMinimumWidth(400)

        layout = QVBoxLayout()

        # Create a list widget for the shared helper files
        shared_helpers_list = QListWidget()
        for name, path in shared_helpers:
            item = QListWidgetItem(name)
            item.setData(Qt.ItemDataRole.UserRole, path)
            shared_helpers_list.addItem(item)

        layout.addWidget(QLabel("Select a shared helper file:"))
        layout.addWidget(shared_helpers_list)

        # Add load button
        button_layout = QHBoxLayout()
        load_button = QPushButton("Load")
        cancel_button = QPushButton("Cancel")
        button_layout.addWidget(load_button)
        button_layout.addWidget(cancel_button)

        layout.addLayout(button_layout)
        dialog.setLayout(layout)

        # Connect buttons
        load_button.clicked.connect(dialog.accept)
        cancel_button.clicked.connect(dialog.reject)

        if dialog.exec() == QDialog.DialogCode.Accepted:
            # Get selected helper file
            selected_item = shared_helpers_list.currentItem()
            if not selected_item:
                return

            source_path = selected_item.data(Qt.ItemDataRole.UserRole)
            file_name = selected_item.text()

            # Get the content
            content = self.helper_manager.load_helper_file(source_path)

            # Create a project-specific helper file
            project_path = os.path.join("projects", self.current_project)
            if self.helper_manager.save_helper_file(file_name, content, project_path):
                # Refresh helper files list
                self.refresh_helper_files()
                QMessageBox.information(self, "Success", f"Helper file '{file_name}' added to project")
            else:
                QMessageBox.critical(self, "Error", f"Failed to add helper file '{file_name}' to project")

    def load_helper_file(self, current, previous):
        """Load the selected helper file into the editor."""
        if not current:
            return

        file_path = current.data(Qt.ItemDataRole.UserRole)

        # Load the file content
        content = self.helper_manager.load_helper_file(file_path)
        self.helpers_editor.setPlainText(content)

    def refresh_helper_files(self):
        """Refresh the helper files list for the current project."""
        self.helper_files_list.clear()

        if not self.current_project:
            return

        # Get the project path
        project_path = os.path.join("projects", self.current_project)

        # Get helper files for the current project
        helper_files = self.helper_manager.get_helper_files(project_path)

        # Add to list
        for name, path in helper_files:
            item = QListWidgetItem(name)
            item.setData(Qt.ItemDataRole.UserRole, path)
            self.helper_files_list.addItem(item)

    def handle_tab_change(self, index):
        """Handle tab changes."""
        # If switching to the templates tab (index 2), reload templates
        if index == 2:
            self.load_templates()
        # If switching to the helper files tab (index 1), refresh helper files
        elif index == 1:
            self.refresh_helper_files()
        # If switching to the data files tab (index 3), refresh data files
        elif index == 3:
            self.refresh_data_files()
        # If switching to the debug tab, update current file info
        elif self.tab_widget.tabText(index) == "Debug" and hasattr(self, 'debug_panel'):
            if self.current_project and self.current_file:
                self.debug_panel.set_current_problem(self.current_file)
                self.debug_panel.add_debug_message(f"Current file: {self.current_file} in project: {self.current_project}", "info")
                # Analyze current file for debuggable code
                self.analyze_code_for_debugging()

    def analyze_code_for_debugging(self):
        """Analyze the current Ruby code to detect debuggable elements."""
        if not hasattr(self, 'debug_panel') or not self.current_file or not self.current_project:
            return

        code = self.code_editor.toPlainText()
        if not code.strip():
            return

        # Add a debug message
        self.debug_panel.add_debug_message("Analyzing code for debuggable elements...", "detail")

        # Look for methods/functions
        method_pattern = r'def\s+([a-zA-Z_][a-zA-Z0-9_]*)'
        methods = re.findall(method_pattern, code)
        if methods:
            self.debug_panel.add_debug_message(f"Found {len(methods)} methods/functions:", "info")
            for method in methods:
                self.debug_panel.add_debug_message(f"  - {method}", "detail")

        # Look for class definitions
        class_pattern = r'class\s+([a-zA-Z_][a-zA-Z0-9_]*)'
        classes = re.findall(class_pattern, code)
        if classes:
            self.debug_panel.add_debug_message(f"Found {len(classes)} classes:", "info")
            for cls in classes:
                self.debug_panel.add_debug_message(f"  - {cls}", "detail")

        # Look for variables
        var_assignment_pattern = r'([a-zA-Z_][a-zA-Z0-9_]*)\s*=\s*[^=]'
        variables = set(re.findall(var_assignment_pattern, code))
        if variables:
            self.debug_panel.add_debug_message(f"Found {len(variables)} variable assignments:", "info")
            for var in sorted(variables):
                # Skip some common non-variables like if, unless, etc.
                if var not in ['if', 'unless', 'while', 'until', 'for', 'def', 'class']:
                    self.debug_panel.add_debug_message(f"  - {var}", "detail")

        # Look for puts/print statements (potential output points)
        output_pattern = r'(puts|print|p)\s'
        outputs = re.findall(output_pattern, code)
        if outputs:
            self.debug_panel.add_debug_message(f"Found {len(outputs)} output statements", "info")

        # Add debug tips for Ruby
        self.debug_panel.add_debug_message("Ruby Debugging Tips:", "important")
        self.debug_panel.add_debug_message("  - Use 'puts' for basic output debugging", "trace")
        self.debug_panel.add_debug_message("  - Use 'p' for inspecting objects", "trace")
        self.debug_panel.add_debug_message("  - Add 'require \"debug\"' to use Ruby's built-in debugger", "trace")
        self.debug_panel.add_debug_message("  - Consider 'binding.irb' for interactive debugging", "trace")

    # Add Ruby-specific debug helper method
    def add_ruby_debug_code(self):
        """Insert Ruby-specific debug code at cursor position."""
        if not self.current_file or not self.current_project:
            return

        # Create debug code menu
        debug_menu = QMenu(self)

        # Add debug code options
        debug_menu.addAction("Add puts debug", lambda: self.insert_debug_code("puts \"DEBUG: \""))
        debug_menu.addAction("Add object inspection", lambda: self.insert_debug_code("p "))
        debug_menu.addAction("Add variable tracking", lambda: self.insert_debug_code("puts \"[var] = \\#{}\".inspect"))
        debug_menu.addAction("Add binding.irb", lambda: self.insert_debug_code("require 'irb'; binding.irb"))
        debug_menu.addAction("Add Ruby debugger", lambda: self.insert_debug_code("require 'debug'; debugger"))
        debug_menu.addAction("Add execution timer", lambda: self.insert_debug_code(
            "start_time = Time.now\n# Code to time goes here\nend_time = Time.now\nputs \"Execution time: \\#{end_time - start_time} seconds\""
        ))

        # Show the menu at cursor position
        cursor_pos = self.code_editor.cursorRect().bottomRight()
        global_pos = self.code_editor.mapToGlobal(cursor_pos)
        debug_menu.exec(global_pos)

    def insert_debug_code(self, code):
        """Insert the given debug code at the current cursor position."""
        self.code_editor.insertPlainText(code)

        # Add a debug message
        if hasattr(self, 'debug_panel'):
            self.debug_panel.add_debug_message(f"Inserted debug code: {code.split()[0]}...", "info")

    def show_template_details(self, current, previous):
        """Show the details of the selected template."""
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
            self.template_description_label.setText(template["description"])
            self.template_code_preview.setPlainText(template["code"])

            # Enable edit button only for user templates
            if hasattr(self, 'edit_template_button'):
                self.edit_template_button.setEnabled(template_key.startswith("user_"))
        else:
            self.template_description_label.setText("")
            self.template_code_preview.setPlainText("")

    def create_new_template(self):
        """Create a new template."""
        dialog = TemplateEditorDialog(self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            # Reload templates to show the new one
            self.load_templates()

    def show_templates_dialog(self):
        """Show the templates dialog to select and insert templates."""
        dialog = TemplatesDialog(self)
        dialog.exec()

    def insert_template(self):
        """Insert the selected template into the code editor."""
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
            self.code_editor.insertPlainText(template["code"])

            # Switch back to the editor tab
            self.tab_widget.setCurrentIndex(0)
        else:
            QMessageBox.warning(self, "Warning", "Could not find the selected template")

    def load_templates(self):
        """Load templates into the templates list."""
        templates = self.templates_manager.load_templates()

        self.templates_list.clear()
        for name, template in templates.items():
            self.templates_list.addItem(template["name"])

        # Select first item if available
        if self.templates_list.count() > 0:
            self.templates_list.setCurrentRow(0)

    def insert_data_loading_code(self):
        """Insert the data loading code into the code editor."""
        if not self.current_data_file:
            QMessageBox.warning(self, "Warning", "No data file selected")
            return

        # Generate code based on file type
        code = self.data_files_manager.generate_loading_code(self.current_data_file)

        # Insert code into editor
        self.code_editor.insertPlainText(code)

        # Switch to editor tab
        self.tab_widget.setCurrentIndex(0)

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

    def refresh_data_files(self):
        """Refresh the data files list."""
        self.data_files_list.clear()

        # Get data files from global directory
        data_files = self.data_files_manager.get_data_files(
            project_path=os.path.join("projects", self.current_project) if self.current_project else None
        )

        # Add to list
        for file_info in data_files:
            item = QListWidgetItem(file_info['name'])
            item.setData(Qt.ItemDataRole.UserRole, file_info)
            self.data_files_list.addItem(item)

        # Select first item if available
        if self.data_files_list.count() > 0:
            self.data_files_list.setCurrentRow(0)

    def on_data_file_selected(self, current, previous):
        """Handle data file selection in the list."""
        if current is None:
            # Clear preview
            self.data_preview_text.clear()
            self.data_file_info_label.setText("No file selected")
            self.insert_data_code_button.setEnabled(False)
            self.save_to_data_dir_button.setEnabled(False)
            self.current_data_file = None
            return

        # Get file info
        file_info = current.data(Qt.ItemDataRole.UserRole)
        self.current_data_file = file_info

        # Load file content for preview
        content, file_info = self.data_files_manager.load_file_content(file_info['path'])

        # Update UI
        self.data_preview_text.setPlainText(content)

        # Update file info
        file_size_kb = file_info['size'] / 1024
        self.data_file_info_label.setText(
            f"File: {file_info['name']}\n"
            f"Type: {file_info['type'].upper()}\n"
            f"Size: {file_size_kb:.2f} KB"
        )

        # Enable insert code button
        self.insert_data_code_button.setEnabled(True)

        # Enable save button only if this is an external file (not in the project's data directory)
        if self.current_project:
            project_data_dir = os.path.normpath(os.path.join("projects", self.current_project, "data"))
            file_dir = os.path.normpath(os.path.dirname(file_info['path']))
            self.save_to_data_dir_button.setEnabled(file_dir != project_data_dir)
        else:
            self.save_to_data_dir_button.setEnabled(False)

    def load_external_data_file(self):
        """Load an external data file."""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Open Data File",
            "",
            "All Files (*.*);; Text Files (*.txt);; CSV Files (*.csv);; JSON Files (*.json);; XML Files (*.xml)"
        )

        if not file_path:
            return

        # Determine file type
        file_path_obj = Path(file_path)
        file_type = self.data_files_manager._get_file_type(file_path_obj)

        # Create file info
        file_info = {
            'name': file_path_obj.name,
            'path': file_path,
            'type': file_type
        }

        # Add to list
        item = QListWidgetItem(file_info['name'])
        item.setData(Qt.ItemDataRole.UserRole, file_info)
        self.data_files_list.addItem(item)

        # Select the new item
        self.data_files_list.setCurrentItem(item)

        # Enable save to data directory button since this is an external file
        self.save_to_data_dir_button.setEnabled(True)

    def save_to_data_directory(self):
        """Save an external data file to the project's data directory."""
        if not self.current_data_file:
            QMessageBox.warning(self, "Warning", "No data file selected")
            return

        if not self.current_project:
            QMessageBox.warning(self, "Warning", "No project selected")
            return

        # Get the source file path
        source_path = self.current_data_file['path']

        # Create data directory for the project if it doesn't exist
        project_path = os.path.join("projects", self.current_project)
        data_dir = os.path.join(project_path, "data")
        os.makedirs(data_dir, exist_ok=True)

        # Get file name from source path
        file_name = os.path.basename(source_path)

        # Create destination path
        destination_path = os.path.join(data_dir, file_name)

        try:
            # Copy the file
            import shutil
            shutil.copy2(source_path, destination_path)

            # Refresh the data files list
            self.refresh_data_files()

            # Store the name so we can select it after refresh
            saved_file_name = file_name

            # Find and select the newly saved file in the list
            for i in range(self.data_files_list.count()):
                item = self.data_files_list.item(i)
                file_info = item.data(Qt.ItemDataRole.UserRole)
                if os.path.basename(file_info['path']) == saved_file_name and os.path.dirname(file_info['path']) == os.path.abspath(data_dir):
                    self.data_files_list.setCurrentItem(item)
                    break

            # Update status
            QMessageBox.information(self, "Success", f"File '{file_name}' saved to project data directory")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save file to data directory: {str(e)}")

    def refresh_projects(self):
        """Refresh the project browser list."""
        # Clear current list
        self.project_browser.clear()

        # Check if projects directory exists
        projects_dir = "projects"
        if not os.path.exists(projects_dir):
            os.makedirs(projects_dir, exist_ok=True)

        # List all directories in the projects folder
        try:
            for item in os.listdir(projects_dir):
                item_path = os.path.join(projects_dir, item)
                if os.path.isdir(item_path):
                    self.project_browser.addItem(item)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load projects: {str(e)}")

        # Restore current project selection if possible
        if self.current_project:
            for i in range(self.project_browser.count()):
                if self.project_browser.item(i).text() == self.current_project:
                    self.project_browser.setCurrentRow(i)
                    break



    def show_code_editor_context_menu(self, position):
        """Show a custom context menu for the code editor."""
        menu = QMenu()

        # Get default actions from the editor
        cursor = self.code_editor.textCursor()

        # Add standard edit actions
        cut_action = menu.addAction("Cut")
        cut_action.triggered.connect(self.code_editor.cut)
        cut_action.setEnabled(cursor.hasSelection())

        copy_action = menu.addAction("Copy")
        copy_action.triggered.connect(self.code_editor.copy)
        copy_action.setEnabled(cursor.hasSelection())

        paste_action = menu.addAction("Paste")
        paste_action.triggered.connect(self.code_editor.paste)

        menu.addSeparator()

        # Add debugging actions if we have debug panel
        if hasattr(self, 'debug_panel'):
            debug_submenu = menu.addMenu("Debug Helpers")

            # Add debug code options
            debug_submenu.addAction("Add puts debug", lambda: self.insert_debug_code("puts \"DEBUG: \""))
            debug_submenu.addAction("Add object inspection", lambda: self.insert_debug_code("p "))
            debug_submenu.addAction("Add variable tracking", lambda: self.insert_debug_code("puts \"[var] = \\#{}\".inspect"))
            debug_submenu.addAction("Add binding.irb", lambda: self.insert_debug_code("require 'irb'; binding.irb"))
            debug_submenu.addAction("Add Ruby debugger", lambda: self.insert_debug_code("require 'debug'; debugger"))
            debug_submenu.addAction("Add execution timer", lambda: self.insert_debug_code(
                "start_time = Time.now\n# Code to time goes here\nend_time = Time.now\nputs \"Execution time: \\#{end_time - start_time} seconds\""
            ))

            menu.addSeparator()

        # Add indentation actions
        indent_action = menu.addAction("Indent")
        indent_action.triggered.connect(self.indent_text)

        dedent_action = menu.addAction("Dedent")
        dedent_action.triggered.connect(self.dedent_text)

        # Show the menu at the requested position
        menu.exec(self.code_editor.mapToGlobal(position))

    def toggle_debug_panel(self):
        """Show or switch to the debug panel tab."""
        # Find the debug tab index
        debug_tab_index = -1
        for i in range(self.tab_widget.count()):
            if self.tab_widget.tabText(i) == "Debug":
                debug_tab_index = i
                break

        if debug_tab_index >= 0:
            # If already on debug tab, switch to editor tab
            if self.tab_widget.currentIndex() == debug_tab_index:
                self.tab_widget.setCurrentIndex(0)  # Switch to editor
            else:
                # Switch to debug tab
                self.tab_widget.setCurrentIndex(debug_tab_index)

    def show_find(self):
        """Show the find widget in the current editor."""
        current_tab = self.tab_widget.currentIndex()
        if current_tab == 0:  # Main editor
            self.code_editor.show_search()
        elif current_tab == 1:  # Helper editor
            self.helpers_editor.show_search()

    def show_find_replace(self):
        """Show the find and replace dialog."""
        if not self.find_replace_dialog:
            self.find_replace_dialog = FindReplaceDialog(self)
            self.find_replace_dialog.findRequested.connect(self.on_find_requested)
            self.find_replace_dialog.replaceRequested.connect(self.on_replace_requested)
            self.find_replace_dialog.replaceAllRequested.connect(self.on_replace_all_requested)
            self.find_replace_dialog.findNext.connect(self.on_find_next_requested)
            self.find_replace_dialog.findPrevious.connect(self.on_find_previous_requested)

        # Get selected text if any
        current_editor = self.get_current_editor()
        if current_editor:
            cursor = current_editor.textCursor()
            if cursor.hasSelection():
                selected_text = cursor.selectedText()
                self.find_replace_dialog.set_find_text(selected_text)

        self.find_replace_dialog.show_and_focus()

    def show_global_search(self):
        """Show the global search dialog."""
        if not self.global_search_dialog:
            self.global_search_dialog = GlobalSearchDialog(self)
            self.global_search_dialog.fileOpenRequested.connect(self.on_global_search_file_open)

        # Set current project path
        if self.current_project:
            project_path = os.path.join("projects", self.current_project)
            self.global_search_dialog.set_project_path(project_path)

        # Get selected text if any
        current_editor = self.get_current_editor()
        if current_editor:
            cursor = current_editor.textCursor()
            if cursor.hasSelection():
                selected_text = cursor.selectedText()
                self.global_search_dialog.search_input.setText(selected_text)

        self.global_search_dialog.show_and_focus()

    def get_current_editor(self):
        """Get the currently active editor."""
        current_tab = self.tab_widget.currentIndex()
        if current_tab == 0:  # Main editor
            return self.code_editor
        elif current_tab == 1:  # Helper editor
            return self.helpers_editor
        return None

    def on_find_requested(self, search_text, options):
        """Handle find requests from the find/replace dialog."""
        current_editor = self.get_current_editor()
        if current_editor:
            current_editor.highlight_search_results(search_text, options)

    def on_replace_requested(self, find_text, replace_text, options):
        """Handle replace requests from the find/replace dialog."""
        current_editor = self.get_current_editor()
        if current_editor:
            # Check if current selection matches the find text
            cursor = current_editor.textCursor()
            if cursor.hasSelection():
                selected_text = cursor.selectedText()
                if self.text_matches(selected_text, find_text, options):
                    current_editor.replace_current_selection(replace_text)
                    # Find next occurrence
                    current_editor.find_next(find_text, options)

    def on_replace_all_requested(self, find_text, replace_text, options):
        """Handle replace all requests from the find/replace dialog."""
        current_editor = self.get_current_editor()
        if current_editor:
            count = current_editor.replace_all(find_text, replace_text, options)
            QMessageBox.information(self, "Replace All", f"Replaced {count} occurrences.")

    def on_find_next_requested(self):
        """Handle find next requests from the find/replace dialog."""
        current_editor = self.get_current_editor()
        if current_editor and self.find_replace_dialog:
            find_text = self.find_replace_dialog.find_input.text()
            options = self.find_replace_dialog.get_search_options()
            current_editor.find_next(find_text, options)

    def on_find_previous_requested(self):
        """Handle find previous requests from the find/replace dialog."""
        current_editor = self.get_current_editor()
        if current_editor and self.find_replace_dialog:
            find_text = self.find_replace_dialog.find_input.text()
            options = self.find_replace_dialog.get_search_options()
            current_editor.find_previous(find_text, options)

    def on_global_search_file_open(self, file_path, line_number):
        """Handle file open requests from global search."""
        # Load the file
        self.load_file_from_path(file_path)

        # Go to the specific line
        if line_number > 0:
            # Get the editor (handle wrapper)
            editor = self.code_editor.editor if hasattr(self.code_editor, 'editor') else self.code_editor

            # Get document and check if line exists
            document = editor.document()
            if line_number <= document.blockCount():
                cursor = editor.textCursor()
                cursor.movePosition(cursor.MoveOperation.Start)
                for _ in range(line_number - 1):
                    if not cursor.movePosition(cursor.MoveOperation.Down):
                        break
                editor.setTextCursor(cursor)
                editor.setFocus()

    def text_matches(self, text, pattern, options):
        """Check if text matches the pattern with given options."""
        if options['case_sensitive']:
            if options['whole_word']:
                import re
                return bool(re.match(r'\b' + re.escape(pattern) + r'\b', text))
            else:
                return text == pattern
        else:
            if options['whole_word']:
                import re
                return bool(re.match(r'\b' + re.escape(pattern) + r'\b', text, re.IGNORECASE))
            else:
                return text.lower() == pattern.lower()

    def _center_window(self):
        """Center the window on the screen"""
        # Get the screen geometry
        screen = QApplication.primaryScreen().geometry()

        # Get the window geometry
        window_geometry = self.frameGeometry()

        # Calculate center point
        center_point = screen.center()

        # Move window to center
        window_geometry.moveCenter(center_point)
        self.move(window_geometry.topLeft())

if __name__ == '__main__':
    app = QApplication(sys.argv)

    # Set application style
    app.setStyle('Fusion')

    # Set dark theme
    palette = app.palette()
    palette.setColor(palette.ColorRole.Window, QColor(53, 53, 53))
    palette.setColor(palette.ColorRole.WindowText, Qt.GlobalColor.white)
    palette.setColor(palette.ColorRole.Base, QColor(25, 25, 25))
    palette.setColor(palette.ColorRole.AlternateBase, QColor(53, 53, 53))
    palette.setColor(palette.ColorRole.ToolTipBase, Qt.GlobalColor.white)
    palette.setColor(palette.ColorRole.ToolTipText, Qt.GlobalColor.white)
    # Remove the default text color to allow syntax highlighting to work
    palette.setColor(palette.ColorRole.Text, Qt.GlobalColor.white)
    palette.setColor(palette.ColorRole.Button, QColor(53, 53, 53))
    palette.setColor(palette.ColorRole.ButtonText, Qt.GlobalColor.white)
    palette.setColor(palette.ColorRole.BrightText, Qt.GlobalColor.red)
    palette.setColor(palette.ColorRole.Link, QColor(42, 130, 218))
    palette.setColor(palette.ColorRole.Highlight, QColor(42, 130, 218))
    palette.setColor(palette.ColorRole.HighlightedText, Qt.GlobalColor.black)
    app.setPalette(palette)

    # Set application icon
    app_icon = QIcon('Ride.png')
    app.setWindowIcon(app_icon)

    window = MainWindow()
    window.setWindowIcon(app_icon)
    window.show()
    sys.exit(app.exec())
