"""
UI components for RIDE - Ruby Integrated Development Environment.
"""

# Import UI components to make them available through the ui package
from ui.code_editor import CodeEditor, CodeEditorWithSearch
from ui.syntax_highlighter import RubySyntaxHighlighter
from ui.terminal_widget import TerminalWidget
from ui.file_browser_widget import FileTreeWidget
from ui.search_widget import SearchWidget
from ui.find_replace_dialog import FindReplaceDialog
from ui.global_search_dialog import GlobalSearchDialog

# This file makes the ui directory a Python package