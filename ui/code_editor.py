from PyQt6.QtWidgets import QPlainTextEdit, QWidget, QToolTip, QVBoxLayout, QMenu
from PyQt6.QtGui import QFont, QTextCharFormat, QColor, QPainter, QTextCursor, QAction, QKeySequence
from PyQt6.QtCore import Qt, QRect, QSize
import re
from ui.syntax_highlighter import RubySyntaxHighlighter
from ui.search_widget import SearchWidget

class LineNumberArea(QWidget):
    def __init__(self, editor):
        super().__init__(editor)
        self.editor = editor
        self.setStyleSheet("""
            QWidget {
                background-color: #2d2d2d;
                border-right: 1px solid #3d3d3d;
            }
        """)
        self.show()  # Explicitly show the widget

    def sizeHint(self):
        return QSize(self.editor.line_number_area_width(), 0)

    def paintEvent(self, event):
        self.editor.line_number_area_paint_event(event)

class CodeEditor(QPlainTextEdit):
    def __init__(self, parent=None, settings_manager=None):
        super().__init__(parent)
        self.settings_manager = settings_manager

        # Set initial font and style
        self.setFont(QFont("Consolas", 12))
        self.setLineWrapMode(QPlainTextEdit.LineWrapMode.NoWrap)
        self.setTabStopDistance(40)  # 4 spaces
        self.setStyleSheet("""
            QPlainTextEdit {
                background-color: #1e1e1e;
                border: none;
                padding: 10px;
            }
        """)

        # Line number area
        self.line_number_area = LineNumberArea(self)
        self.line_number_area.show()  # Explicitly show the line number area
        self.blockCountChanged.connect(self.update_line_number_area_width)
        self.updateRequest.connect(self.update_line_number_area)
        self.update_line_number_area_width(0)

        # Syntax highlighter
        self.highlighter = RubySyntaxHighlighter(self.document(), settings_manager)

        # Error highlighting
        self.error_lines = {}  # Dictionary to store error lines and their messages
        self.error_format = QTextCharFormat()
        self.error_format.setBackground(QColor("#4a1f1f"))
        self.error_format.setUnderlineColor(QColor("#ff6b6b"))
        self.error_format.setUnderlineStyle(QTextCharFormat.UnderlineStyle.WaveUnderline)

        # Auto-indentation
        self.textChanged.connect(self.handle_text_change)
        self.last_cursor_position = 0

    def line_number_area_width(self):
        digits = len(str(max(1, self.blockCount())))
        space = 3 + self.fontMetrics().horizontalAdvance('9') * digits
        return max(space, 30)  # Ensure minimum width of 30 pixels

    def update_line_number_area_width(self, _):
        width = self.line_number_area_width()
        self.setViewportMargins(width, 0, 0, 0)

    def update_line_number_area(self, rect, dy):
        if dy:
            self.line_number_area.scroll(0, dy)
        else:
            self.line_number_area.update(0, rect.y(), self.line_number_area.width(), rect.height())
        if rect.contains(self.viewport().rect()):
            self.update_line_number_area_width(0)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        cr = self.contentsRect()
        width = self.line_number_area_width()
        self.line_number_area.setGeometry(QRect(cr.left(), cr.top(), width, cr.height()))

    def line_number_area_paint_event(self, event):
        painter = QPainter(self.line_number_area)
        painter.fillRect(event.rect(), QColor("#2d2d2d"))

        # Use the same font as the editor
        painter.setFont(self.font())

        block = self.firstVisibleBlock()
        block_number = block.blockNumber()
        offset = self.contentOffset()
        top = self.blockBoundingGeometry(block).translated(offset).top()
        bottom = top + self.blockBoundingRect(block).height()

        while block.isValid() and top <= event.rect().bottom():
            if block.isVisible() and bottom >= event.rect().top():
                number = str(block_number + 1)

                # Check if this line has an error
                if block_number in self.error_lines:
                    # Use red color for line numbers with errors
                    painter.setPen(QColor("#ff6b6b"))
                else:
                    # Use normal color for other line numbers
                    painter.setPen(QColor("#d4d4d4"))

                painter.drawText(0, int(top), self.line_number_area.width() - 5, self.fontMetrics().height(),
                               Qt.AlignmentFlag.AlignRight, number)

            block = block.next()
            top = bottom
            bottom = top + self.blockBoundingRect(block).height()
            block_number += 1

    def highlight_error_line(self, line_number, error_message):
        """Highlight a specific line with an error message."""
        # Convert line number to block number (0-based)
        block_number = line_number - 1

        # Store the error message
        self.error_lines[block_number] = error_message

        # Get the block
        block = self.document().findBlockByNumber(block_number)
        if block.isValid():
            # Create a cursor for the block
            cursor = QTextCursor(block)
            cursor.select(QTextCursor.SelectionType.LineUnderCursor)

            # Apply the error format
            cursor.mergeCharFormat(self.error_format)

            # Update the line number area
            self.line_number_area.update()

    def clear_error_highlights(self):
        """Clear all error highlights."""
        # Clear the error lines dictionary
        self.error_lines.clear()

        # Clear the formatting
        cursor = QTextCursor(self.document())
        cursor.select(QTextCursor.SelectionType.Document)
        cursor.setCharFormat(QTextCharFormat())

        # Clear the tooltip
        QToolTip.hideText()

        # Update the line number area
        self.line_number_area.update()

    def mouseMoveEvent(self, event):
        """Show error tooltip when hovering over error lines."""
        # Get the cursor position
        cursor = self.cursorForPosition(event.pos())
        block_number = cursor.blockNumber()

        # Check if this line has an error
        if block_number in self.error_lines:
            # Show the error message as a tooltip
            QToolTip.showText(event.globalPosition().toPoint(), self.error_lines[block_number])
        else:
            QToolTip.hideText()

        super().mouseMoveEvent(event)

    def get_indentation_level(self, text):
        """Calculate the indentation level of a line of text."""
        return len(text) - len(text.lstrip())

    def should_increase_indent(self, text):
        """Check if the current line should increase indentation for the next line."""
        # Remove comments and whitespace
        text = text.split('#')[0].strip()
        if not text:
            return False

        # Check for statements that should increase indentation
        increase_patterns = [
            r'(class|module|def)\s+\w+',  # Class, module or method definition
            r'if\s+.+',                   # If statement
            r'elsif\s+.+',                # Elsif statement
            r'else\s*$',                  # Else statement
            r'case\s+.+',                 # Case statement
            r'when\s+.+',                 # When clause
            r'unless\s+.+',               # Unless statement
            r'for\s+.+\s+in\s+.+',        # For loop
            r'while\s+.+',                # While loop
            r'until\s+.+',                # Until loop
            r'begin\s*$',                 # Begin block
            r'rescue\s*.*$',              # Rescue block
            r'ensure\s*$',                # Ensure block
            r'do(\s*|$|\s+\|.*\|)',       # Do block with or without arguments
        ]

        for pattern in increase_patterns:
            if re.search(pattern, text):
                return True
        return False

    def should_decrease_indent(self, text):
        """Check if the current line should decrease indentation for the next line."""
        # Remove comments and whitespace
        text = text.split('#')[0].strip()
        if not text:
            return False

        # Check for statements that should decrease indentation
        decrease_patterns = [
            r'^\s*(end|else|elsif|when|rescue|ensure)\s*$',  # Ruby block endings
            r'^\s*end\s+.*$',                                # End with something after
            r'^\s*return\s*.*$',                             # Return statement
            r'^\s*break\s*$',                                # Break statement
            r'^\s*next\s*$',                                 # Next statement
        ]

        for pattern in decrease_patterns:
            if re.search(pattern, text):
                return True
        return False

    def handle_text_change(self):
        """Handle text changes and implement auto-indentation."""
        cursor = self.textCursor()
        current_position = cursor.position()

        # Check if we just added a new line (Enter/Return was pressed)
        if current_position > self.last_cursor_position and self.toPlainText()[current_position-1] == '\n':
            # Get the current block (line)
            current_block = cursor.block()
            previous_block = current_block.previous()

            if previous_block.isValid():
                # Get the text of the previous line
                previous_text = previous_block.text()

                # Calculate base indentation
                base_indent = self.get_indentation_level(previous_text)

                # Check if we should increase or decrease indentation
                if self.should_increase_indent(previous_text):
                    base_indent += 4  # Increase by one level (4 spaces)
                elif self.should_decrease_indent(previous_text):
                    base_indent = max(0, base_indent - 4)  # Decrease by one level

                # Apply the indentation
                cursor.insertText(' ' * base_indent)

        # Update the last cursor position
        self.last_cursor_position = current_position

    def keyPressEvent(self, event):
        """Handle key press events, specifically Tab and Shift+Tab for indentation."""
        # Handle Tab key for indentation
        if event.key() == Qt.Key.Key_Tab:
            # Check if Shift modifier is pressed
            if event.modifiers() & Qt.KeyboardModifier.ShiftModifier:
                # Shift+Tab for dedent
                self.dedent_text()
            else:
                # Tab for indent
                self.indent_text()
            return  # Don't call super() to prevent default Tab behavior

        # Handle Shift+Tab as Backtab (some systems send this instead)
        elif event.key() == Qt.Key.Key_Backtab:
            self.dedent_text()
            return

        # For all other keys, use default behavior
        super().keyPressEvent(event)

    def indent_text(self):
        """Indent selected text or current line by 4 spaces."""
        cursor = self.textCursor()

        if cursor.hasSelection():
            # Indent selected lines
            self.indent_selected_lines(cursor)
        else:
            # Insert 4 spaces at cursor position
            cursor.insertText("    ")

    def dedent_text(self):
        """Dedent selected text or current line by 4 spaces."""
        cursor = self.textCursor()

        if cursor.hasSelection():
            # Dedent selected lines
            self.dedent_selected_lines(cursor)
        else:
            # Remove up to 4 spaces before cursor
            self.dedent_current_line(cursor)

    def indent_selected_lines(self, cursor):
        """Indent all lines in the selection."""
        # Get selection boundaries
        start = cursor.selectionStart()
        end = cursor.selectionEnd()

        # Move to start and get block
        cursor.setPosition(start)
        start_block = cursor.blockNumber()

        # Move to end and get block
        cursor.setPosition(end)
        end_block = cursor.blockNumber()

        # Begin edit block for undo
        cursor.beginEditBlock()

        # Process each line
        for block_num in range(start_block, end_block + 1):
            # Get the block for this line
            block = self.document().findBlockByNumber(block_num)
            if not block.isValid():
                continue

            # Create cursor for this block
            line_cursor = QTextCursor(block)
            line_cursor.movePosition(QTextCursor.MoveOperation.StartOfBlock)

            # Insert 4 spaces at beginning of line
            line_cursor.insertText("    ")

        cursor.endEditBlock()

    def dedent_selected_lines(self, cursor):
        """Dedent all lines in the selection."""
        # Get selection boundaries
        start = cursor.selectionStart()
        end = cursor.selectionEnd()

        # Move to start and get block
        cursor.setPosition(start)
        start_block = cursor.blockNumber()

        # Move to end and get block
        cursor.setPosition(end)
        end_block = cursor.blockNumber()

        # Begin edit block for undo
        cursor.beginEditBlock()

        # Process each line from bottom to top to prevent position shifts
        for block_num in range(end_block, start_block - 1, -1):
            # Get the block for this line
            block = self.document().findBlockByNumber(block_num)
            if not block.isValid():
                continue

            # Create cursor for this block
            line_cursor = QTextCursor(block)
            line_cursor.movePosition(QTextCursor.MoveOperation.StartOfBlock)

            # Get line text and check for leading spaces
            line_text = block.text()
            spaces_to_remove = min(4, len(line_text) - len(line_text.lstrip(' ')))

            if spaces_to_remove > 0:
                # Select the spaces to remove
                line_cursor.movePosition(QTextCursor.MoveOperation.Right,
                                      QTextCursor.MoveMode.KeepAnchor,
                                      spaces_to_remove)
                # Remove them
                line_cursor.removeSelectedText()

        cursor.endEditBlock()

    def dedent_current_line(self, cursor):
        """Dedent the current line by removing up to 4 spaces."""
        # Move to start of line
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

    def contextMenuEvent(self, event):
        """Show context menu with editing options."""
        # Get the cursor position
        cursor = self.cursorForPosition(event.pos())
        block_number = cursor.blockNumber()

        # Create context menu
        menu = QMenu(self)

        # Add standard editing actions
        undo_action = QAction("Undo", self)
        undo_action.setShortcut("Ctrl+Z")
        undo_action.triggered.connect(self.undo)
        undo_action.setEnabled(self.document().isUndoAvailable())
        menu.addAction(undo_action)

        redo_action = QAction("Redo", self)
        redo_action.setShortcut("Ctrl+Y")
        redo_action.triggered.connect(self.redo)
        redo_action.setEnabled(self.document().isRedoAvailable())
        menu.addAction(redo_action)

        menu.addSeparator()

        cut_action = QAction("Cut", self)
        cut_action.setShortcut("Ctrl+X")
        cut_action.triggered.connect(self.cut)
        cut_action.setEnabled(self.textCursor().hasSelection())
        menu.addAction(cut_action)

        copy_action = QAction("Copy", self)
        copy_action.setShortcut("Ctrl+C")
        copy_action.triggered.connect(self.copy)
        copy_action.setEnabled(self.textCursor().hasSelection())
        menu.addAction(copy_action)

        paste_action = QAction("Paste", self)
        paste_action.setShortcut("Ctrl+V")
        paste_action.triggered.connect(self.paste)
        menu.addAction(paste_action)

        menu.addSeparator()

        select_all_action = QAction("Select All", self)
        select_all_action.setShortcut("Ctrl+A")
        select_all_action.triggered.connect(self.selectAll)
        menu.addAction(select_all_action)

        menu.addSeparator()

        # Add indent/dedent actions
        indent_action = QAction("Indent", self)
        indent_action.setShortcut("Tab")
        indent_action.triggered.connect(self.indent_text)
        menu.addAction(indent_action)

        dedent_action = QAction("Dedent", self)
        dedent_action.setShortcut("Shift+Tab")
        dedent_action.triggered.connect(self.dedent_text)
        menu.addAction(dedent_action)

        # Check if this line has an error and add error info if present
        if block_number in self.error_lines:
            menu.addSeparator()
            error_action = QAction(f"Error: {self.error_lines[block_number]}", self)
            error_action.setEnabled(False)  # Make it non-clickable, just informational
            menu.addAction(error_action)

            show_error_action = QAction("Show Error Details", self)
            show_error_action.triggered.connect(lambda: QToolTip.showText(event.globalPos(), self.error_lines[block_number]))
            menu.addAction(show_error_action)

        # Show the menu
        menu.exec(event.globalPos())

    def update_highlighting(self):
        """Update syntax highlighting based on current settings."""
        if self.highlighter:
            self.highlighter.update_highlighting_rules()
            self.highlighter.rehighlight()

    def find_text(self, search_text, options=None):
        """Find text in the editor and return match information."""
        if not search_text:
            return []

        if options is None:
            options = {'case_sensitive': False, 'whole_word': False, 'regex': False}

        # Compile regex pattern
        flags = 0 if options['case_sensitive'] else re.IGNORECASE

        if options['regex']:
            try:
                pattern = re.compile(search_text, flags)
            except re.error:
                return []
        else:
            escaped_text = re.escape(search_text)
            if options['whole_word']:
                escaped_text = r'\b' + escaped_text + r'\b'
            pattern = re.compile(escaped_text, flags)

        # Find all matches
        text = self.toPlainText()
        matches = []
        for match in pattern.finditer(text):
            matches.append((match.start(), match.end()))

        return matches

    def highlight_search_results(self, search_text, options=None):
        """Highlight all search results in the editor."""
        # Clear previous highlights
        self.clear_search_highlights()

        if not search_text:
            return 0

        matches = self.find_text(search_text, options)

        # Create highlight format
        highlight_format = QTextCharFormat()
        highlight_format.setBackground(QColor("#3a3d41"))  # Dark gray background
        highlight_format.setForeground(QColor("#ffffff"))  # White text

        # Apply highlights
        cursor = self.textCursor()
        for start, end in matches:
            cursor.setPosition(start)
            cursor.setPosition(end, QTextCursor.MoveMode.KeepAnchor)
            cursor.mergeCharFormat(highlight_format)

        return len(matches)

    def clear_search_highlights(self):
        """Clear all search highlights."""
        cursor = QTextCursor(self.document())
        cursor.select(QTextCursor.SelectionType.Document)

        # Create a format with default colors
        default_format = QTextCharFormat()
        cursor.setCharFormat(default_format)

        # Re-apply syntax highlighting
        if self.highlighter:
            self.highlighter.rehighlight()

    def find_next(self, search_text, options=None):
        """Find the next occurrence of the search text."""
        if not search_text:
            return False

        matches = self.find_text(search_text, options)
        if not matches:
            return False

        current_pos = self.textCursor().position()

        # Find the next match after current position
        for start, end in matches:
            if start > current_pos:
                cursor = self.textCursor()
                cursor.setPosition(start)
                cursor.setPosition(end, QTextCursor.MoveMode.KeepAnchor)
                self.setTextCursor(cursor)
                return True

        # If no match found after current position, wrap to beginning
        if matches:
            start, end = matches[0]
            cursor = self.textCursor()
            cursor.setPosition(start)
            cursor.setPosition(end, QTextCursor.MoveMode.KeepAnchor)
            self.setTextCursor(cursor)
            return True

        return False

    def find_previous(self, search_text, options=None):
        """Find the previous occurrence of the search text."""
        if not search_text:
            return False

        matches = self.find_text(search_text, options)
        if not matches:
            return False

        current_pos = self.textCursor().selectionStart()

        # Find the previous match before current position
        for start, end in reversed(matches):
            if start < current_pos:
                cursor = self.textCursor()
                cursor.setPosition(start)
                cursor.setPosition(end, QTextCursor.MoveMode.KeepAnchor)
                self.setTextCursor(cursor)
                return True

        # If no match found before current position, wrap to end
        if matches:
            start, end = matches[-1]
            cursor = self.textCursor()
            cursor.setPosition(start)
            cursor.setPosition(end, QTextCursor.MoveMode.KeepAnchor)
            self.setTextCursor(cursor)
            return True

        return False

    def replace_current_selection(self, replace_text):
        """Replace the current selection with the replace text."""
        cursor = self.textCursor()
        if cursor.hasSelection():
            cursor.insertText(replace_text)
            return True
        return False

    def replace_all(self, search_text, replace_text, options=None):
        """Replace all occurrences of search_text with replace_text."""
        if not search_text:
            return 0

        matches = self.find_text(search_text, options)
        if not matches:
            return 0

        # Replace from end to beginning to maintain positions
        cursor = self.textCursor()
        cursor.beginEditBlock()

        count = 0
        for start, end in reversed(matches):
            cursor.setPosition(start)
            cursor.setPosition(end, QTextCursor.MoveMode.KeepAnchor)
            cursor.insertText(replace_text)
            count += 1

        cursor.endEditBlock()
        return count


class CodeEditorWithSearch(QWidget):
    """
    A wrapper widget that combines CodeEditor with search functionality.
    """

    def __init__(self, parent=None, settings_manager=None):
        super().__init__(parent)
        self.setup_ui(settings_manager)
        self.current_matches = []
        self.current_match_index = -1

    def setup_ui(self, settings_manager):
        """Set up the UI with editor and search widget."""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # Search widget (initially hidden)
        self.search_widget = SearchWidget(self)
        self.search_widget.searchRequested.connect(self.on_search_requested)
        self.search_widget.findNext.connect(self.find_next)
        self.search_widget.findPrevious.connect(self.find_previous)
        self.search_widget.closeRequested.connect(self.close_search)
        layout.addWidget(self.search_widget)

        # Code editor
        self.editor = CodeEditor(self, settings_manager)
        layout.addWidget(self.editor)

        # Set up shortcuts
        self.setup_shortcuts()

    def setup_shortcuts(self):
        """Set up keyboard shortcuts for search functionality."""
        # Ctrl+F to show search
        find_action = QAction(self)
        find_action.setShortcut(QKeySequence("Ctrl+F"))
        find_action.triggered.connect(self.show_search)
        self.addAction(find_action)

    def show_search(self):
        """Show the search widget."""
        # Get selected text if any
        cursor = self.editor.textCursor()
        if cursor.hasSelection():
            selected_text = cursor.selectedText()
            self.search_widget.set_search_text(selected_text)

        self.search_widget.show_search()

    def close_search(self):
        """Close the search widget and clear highlights."""
        self.editor.clear_search_highlights()
        self.current_matches = []
        self.current_match_index = -1

    def on_search_requested(self, search_text, options):
        """Handle search requests from the search widget."""
        if not search_text:
            self.editor.clear_search_highlights()
            self.current_matches = []
            self.current_match_index = -1
            self.search_widget.update_match_count(0, 0)
            return

        # Highlight all matches
        match_count = self.editor.highlight_search_results(search_text, options)
        self.current_matches = self.editor.find_text(search_text, options)

        if match_count > 0:
            # Find current match based on cursor position
            current_pos = self.editor.textCursor().position()
            self.current_match_index = 0

            for i, (start, end) in enumerate(self.current_matches):
                if start >= current_pos:
                    self.current_match_index = i
                    break

            self.search_widget.update_match_count(self.current_match_index + 1, match_count)
        else:
            self.current_match_index = -1
            self.search_widget.update_match_count(0, 0)

    def find_next(self):
        """Find the next match."""
        search_text = self.search_widget.get_search_text()
        if search_text and self.current_matches:
            options = self.search_widget.get_search_options()
            if self.editor.find_next(search_text, options):
                # Update match index
                current_pos = self.editor.textCursor().selectionStart()
                for i, (start, end) in enumerate(self.current_matches):
                    if start == current_pos:
                        self.current_match_index = i
                        break
                self.search_widget.update_match_count(self.current_match_index + 1, len(self.current_matches))

    def find_previous(self):
        """Find the previous match."""
        search_text = self.search_widget.get_search_text()
        if search_text and self.current_matches:
            options = self.search_widget.get_search_options()
            if self.editor.find_previous(search_text, options):
                # Update match index
                current_pos = self.editor.textCursor().selectionStart()
                for i, (start, end) in enumerate(self.current_matches):
                    if start == current_pos:
                        self.current_match_index = i
                        break
                self.search_widget.update_match_count(self.current_match_index + 1, len(self.current_matches))

    # Delegate common editor methods
    def toPlainText(self):
        return self.editor.toPlainText()

    def setPlainText(self, text):
        self.editor.setPlainText(text)

    def insertPlainText(self, text):
        self.editor.insertPlainText(text)

    def textCursor(self):
        return self.editor.textCursor()

    def setTextCursor(self, cursor):
        self.editor.setTextCursor(cursor)

    def document(self):
        return self.editor.document()

    def setReadOnly(self, readonly):
        self.editor.setReadOnly(readonly)

    def isReadOnly(self):
        return self.editor.isReadOnly()

    def setFocus(self):
        self.editor.setFocus()

    def highlight_error_line(self, line_number, error_message):
        self.editor.highlight_error_line(line_number, error_message)

    def clear_error_highlights(self):
        self.editor.clear_error_highlights()

    def update_highlighting(self):
        self.editor.update_highlighting()

    def indent_text(self):
        """Delegate indent_text to the editor."""
        self.editor.indent_text()

    def dedent_text(self):
        """Delegate dedent_text to the editor."""
        self.editor.dedent_text()