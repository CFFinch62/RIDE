from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLineEdit,
                            QPushButton, QCheckBox, QLabel, QTreeWidget,
                            QTreeWidgetItem, QSplitter, QTextEdit)
from PyQt6.QtGui import QKeySequence, QAction
from PyQt6.QtCore import Qt, pyqtSignal, QThread, QObject
import os
import re

class SearchWorker(QObject):
    """Worker thread for performing file searches."""
    
    searchProgress = pyqtSignal(str)  # current file being searched
    searchResult = pyqtSignal(str, int, str, str)  # file_path, line_number, line_content, match
    searchFinished = pyqtSignal(int)  # total matches found
    
    def __init__(self, search_text, search_path, options):
        super().__init__()
        self.search_text = search_text
        self.search_path = search_path
        self.options = options
        self.should_stop = False
        
    def stop(self):
        """Stop the search operation."""
        self.should_stop = True
        
    def search_files(self):
        """Perform the file search."""
        total_matches = 0
        
        # Compile regex pattern based on options
        flags = 0 if self.options['case_sensitive'] else re.IGNORECASE
        
        if self.options['regex']:
            try:
                pattern = re.compile(self.search_text, flags)
            except re.error:
                return
        else:
            escaped_text = re.escape(self.search_text)
            if self.options['whole_word']:
                escaped_text = r'\b' + escaped_text + r'\b'
            pattern = re.compile(escaped_text, flags)
        
        # Search through files
        for root, dirs, files in os.walk(self.search_path):
            if self.should_stop:
                break
                
            # Filter to Ruby files and text files
            for file in files:
                if self.should_stop:
                    break
                    
                if file.endswith(('.rb', '.txt', '.md', '.json', '.yml', '.yaml')):
                    file_path = os.path.join(root, file)
                    self.searchProgress.emit(file_path)
                    
                    try:
                        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                            for line_num, line in enumerate(f, 1):
                                if self.should_stop:
                                    break
                                    
                                matches = pattern.finditer(line)
                                for match in matches:
                                    total_matches += 1
                                    self.searchResult.emit(
                                        file_path, 
                                        line_num, 
                                        line.rstrip(), 
                                        match.group()
                                    )
                    except Exception:
                        # Skip files that can't be read
                        continue
        
        self.searchFinished.emit(total_matches)

class GlobalSearchDialog(QDialog):
    """
    A dialog for searching across all files in the current project.
    """
    
    # Signals
    fileOpenRequested = pyqtSignal(str, int)  # file_path, line_number
    
    def __init__(self, parent=None, current_project_path=None):
        super().__init__(parent)
        self.current_project_path = current_project_path or os.getcwd()
        self.search_thread = None
        self.search_worker = None
        
        self.setWindowTitle("Search in Files")
        self.setModal(False)
        self.resize(800, 600)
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
            QTreeWidget {
                background-color: #1e1e1e;
                border: 1px solid #3d3d3d;
                color: #d4d4d4;
                font-family: 'Consolas', 'Monaco', monospace;
                font-size: 11px;
            }
            QTreeWidget::item {
                padding: 2px;
            }
            QTreeWidget::item:selected {
                background-color: #094771;
            }
            QTextEdit {
                background-color: #1e1e1e;
                border: 1px solid #3d3d3d;
                color: #d4d4d4;
                font-family: 'Consolas', 'Monaco', monospace;
                font-size: 11px;
            }
            QLabel {
                color: #d4d4d4;
                font-size: 12px;
            }
        """)
        
        layout = QVBoxLayout(self)
        
        # Search input section
        search_layout = QHBoxLayout()
        
        search_layout.addWidget(QLabel("Search:"))
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Enter search text...")
        self.search_input.returnPressed.connect(self.start_search)
        search_layout.addWidget(self.search_input)
        
        self.search_btn = QPushButton("Search")
        self.search_btn.clicked.connect(self.start_search)
        search_layout.addWidget(self.search_btn)
        
        self.stop_btn = QPushButton("Stop")
        self.stop_btn.clicked.connect(self.stop_search)
        self.stop_btn.setEnabled(False)
        search_layout.addWidget(self.stop_btn)
        
        layout.addLayout(search_layout)
        
        # Options
        options_layout = QHBoxLayout()
        
        self.case_sensitive_cb = QCheckBox("Match case")
        options_layout.addWidget(self.case_sensitive_cb)
        
        self.whole_word_cb = QCheckBox("Match whole word")
        options_layout.addWidget(self.whole_word_cb)
        
        self.regex_cb = QCheckBox("Use regular expressions")
        options_layout.addWidget(self.regex_cb)
        
        options_layout.addStretch()
        
        # Path info
        self.path_label = QLabel(f"Searching in: {self.current_project_path}")
        options_layout.addWidget(self.path_label)
        
        layout.addLayout(options_layout)
        
        # Results section
        splitter = QSplitter(Qt.Orientation.Vertical)
        
        # Results tree
        self.results_tree = QTreeWidget()
        self.results_tree.setHeaderLabels(["File", "Line", "Match"])
        self.results_tree.setRootIsDecorated(True)
        self.results_tree.itemDoubleClicked.connect(self.on_result_double_clicked)
        self.results_tree.currentItemChanged.connect(self.on_result_selected)
        splitter.addWidget(self.results_tree)
        
        # Preview pane
        self.preview_text = QTextEdit()
        self.preview_text.setReadOnly(True)
        self.preview_text.setMaximumHeight(150)
        splitter.addWidget(self.preview_text)
        
        splitter.setSizes([400, 150])
        layout.addWidget(splitter)
        
        # Status
        status_layout = QHBoxLayout()
        self.status_label = QLabel("Ready to search")
        status_layout.addWidget(self.status_label)
        status_layout.addStretch()
        
        self.close_btn = QPushButton("Close")
        self.close_btn.clicked.connect(self.close)
        status_layout.addWidget(self.close_btn)
        
        layout.addLayout(status_layout)
        
    def setup_shortcuts(self):
        """Set up keyboard shortcuts."""
        # Escape to close
        escape_action = QAction(self)
        escape_action.setShortcut(QKeySequence(Qt.Key.Key_Escape))
        escape_action.triggered.connect(self.close)
        self.addAction(escape_action)
        
        # Enter to search
        enter_action = QAction(self)
        enter_action.setShortcut(QKeySequence(Qt.Key.Key_Return))
        enter_action.triggered.connect(self.start_search)
        self.addAction(enter_action)
        
    def start_search(self):
        """Start the search operation."""
        search_text = self.search_input.text().strip()
        if not search_text:
            return
            
        # Clear previous results
        self.results_tree.clear()
        self.preview_text.clear()
        
        # Update UI
        self.search_btn.setEnabled(False)
        self.stop_btn.setEnabled(True)
        self.status_label.setText("Searching...")
        
        # Get search options
        options = {
            'case_sensitive': self.case_sensitive_cb.isChecked(),
            'whole_word': self.whole_word_cb.isChecked(),
            'regex': self.regex_cb.isChecked()
        }
        
        # Start search in thread
        self.search_thread = QThread()
        self.search_worker = SearchWorker(search_text, self.current_project_path, options)
        self.search_worker.moveToThread(self.search_thread)
        
        # Connect signals
        self.search_thread.started.connect(self.search_worker.search_files)
        self.search_worker.searchProgress.connect(self.on_search_progress)
        self.search_worker.searchResult.connect(self.on_search_result)
        self.search_worker.searchFinished.connect(self.on_search_finished)
        self.search_thread.finished.connect(self.search_thread.deleteLater)
        
        self.search_thread.start()
        
    def stop_search(self):
        """Stop the current search operation."""
        if self.search_worker:
            self.search_worker.stop()
            # Disconnect so the worker's own (delayed) searchFinished signal
            # doesn't overwrite the "stopped" status set below.
            try:
                self.search_worker.searchFinished.disconnect(self.on_search_finished)
            except TypeError:
                pass
        self.on_search_finished(0)
        
    def on_search_progress(self, file_path):
        """Handle search progress updates."""
        relative_path = os.path.relpath(file_path, self.current_project_path)
        self.status_label.setText(f"Searching: {relative_path}")
        
    def on_search_result(self, file_path, line_number, line_content, match):
        """Handle a search result."""
        relative_path = os.path.relpath(file_path, self.current_project_path)
        
        # Find or create file item
        file_item = None
        for i in range(self.results_tree.topLevelItemCount()):
            item = self.results_tree.topLevelItem(i)
            if item.text(0) == relative_path:
                file_item = item
                break
                
        if not file_item:
            file_item = QTreeWidgetItem(self.results_tree)
            file_item.setText(0, relative_path)
            file_item.setData(0, Qt.ItemDataRole.UserRole, file_path)
            
        # Add match item
        match_item = QTreeWidgetItem(file_item)
        match_item.setText(0, "")
        match_item.setText(1, str(line_number))
        match_item.setText(2, line_content.strip())
        match_item.setData(0, Qt.ItemDataRole.UserRole, (file_path, line_number))
        
        # Expand file item
        file_item.setExpanded(True)
        
    def on_search_finished(self, total_matches):
        """Handle search completion."""
        self.search_btn.setEnabled(True)
        self.stop_btn.setEnabled(False)
        
        if total_matches == 0:
            self.status_label.setText("No matches found")
        else:
            self.status_label.setText(f"Found {total_matches} matches")
            
        if self.search_thread:
            self.search_thread.quit()
            self.search_thread.wait()
            
    def on_result_selected(self, current, previous):
        """Handle result selection for preview."""
        if not current:
            return
            
        data = current.data(0, Qt.ItemDataRole.UserRole)
        if isinstance(data, tuple):
            file_path, line_number = data
            self.show_file_preview(file_path, line_number)
            
    def on_result_double_clicked(self, item, column):
        """Handle double-click on result to open file."""
        data = item.data(0, Qt.ItemDataRole.UserRole)
        if isinstance(data, tuple):
            file_path, line_number = data
            self.fileOpenRequested.emit(file_path, line_number)
            
    def show_file_preview(self, file_path, line_number):
        """Show a preview of the file around the match."""
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                lines = f.readlines()
                
            # Show context around the match
            start_line = max(0, line_number - 3)
            end_line = min(len(lines), line_number + 3)
            
            preview_lines = []
            for i in range(start_line, end_line):
                prefix = ">>> " if i == line_number - 1 else "    "
                preview_lines.append(f"{prefix}{i+1:4d}: {lines[i].rstrip()}")
                
            self.preview_text.setPlainText('\n'.join(preview_lines))
            
        except Exception:
            self.preview_text.setPlainText("Could not preview file")
            
    def set_project_path(self, path):
        """Set the project path for searching."""
        self.current_project_path = path
        self.path_label.setText(f"Searching in: {path}")
        
    def show_and_focus(self):
        """Show the dialog and focus on the search input."""
        self.show()
        self.search_input.setFocus()
        self.search_input.selectAll()
        self.raise_()
        self.activateWindow()
