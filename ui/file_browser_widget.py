"""
FileTreeWidget - A hierarchical file browser widget for PyDE

This widget displays a directory structure with files and folders in a tree view,
allowing navigation and management of the entire project file structure.
"""

from PyQt6.QtWidgets import (
    QTreeView, QMenu, QInputDialog,
    QMessageBox, QVBoxLayout, QWidget, QHBoxLayout,
    QPushButton
)
from PyQt6.QtCore import Qt, QDir, pyqtSignal, QModelIndex, QFile
from PyQt6.QtGui import QIcon, QAction, QStandardItemModel, QStandardItem
import os
import shutil
import time

class FileTreeWidget(QWidget):
    """
    A widget that displays a file system tree and allows navigation
    and file operations within a project.
    """
    # Signals when a file is selected
    fileSelected = pyqtSignal(str)
    # Signal when a folder or file is added/deleted/renamed
    fileStructureChanged = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)

        # Set up layout
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        # Create item model
        self.model = QStandardItemModel()
        self.model.setHorizontalHeaderLabels(["Name"])

        # Configure tree view
        self.tree_view = QTreeView()
        self.tree_view.setModel(self.model)
        self.tree_view.setAnimated(False)
        self.tree_view.setIndentation(20)
        self.tree_view.setSortingEnabled(True)

        # Connect signals
        self.tree_view.clicked.connect(self._on_item_clicked)
        self.tree_view.doubleClicked.connect(self._on_item_double_clicked)
        self.tree_view.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.tree_view.customContextMenuRequested.connect(self._show_context_menu)

        # Add tree view to layout
        layout.addWidget(self.tree_view)

        # Button layout for file operations
        button_layout = QHBoxLayout()

        # Add file/folder buttons
        self.new_file_button = QPushButton("New File")
        self.new_folder_button = QPushButton("New Folder")
        self.delete_button = QPushButton("Delete")

        self.new_file_button.clicked.connect(self.create_new_file)
        self.new_folder_button.clicked.connect(self.create_new_folder)
        self.delete_button.clicked.connect(lambda: self.delete_selected())

        button_layout.addWidget(self.new_file_button)
        button_layout.addWidget(self.new_folder_button)
        button_layout.addWidget(self.delete_button)

        layout.addLayout(button_layout)

        # Set properties
        self.setMinimumWidth(200)
        self.current_project_path = None

    def set_root_path(self, path):
        """Set the root path for the file browser."""
        if not os.path.exists(path):
            os.makedirs(path, exist_ok=True)

        self.current_project_path = path
        self._populate_model(path)

    def _populate_model(self, root_path):
        """Populate the model with items from the file system."""
        self.model.clear()
        self.model.setHorizontalHeaderLabels(["Name"])

        # Create the root item (project folder)
        root_item = QStandardItem(os.path.basename(root_path))
        root_item.setData(root_path, Qt.ItemDataRole.UserRole)

        self.model.appendRow(root_item)

        # Recursively add all files and folders
        self._add_children(root_item, root_path)

        # Expand the root node
        self.tree_view.expand(root_item.index())

    def _add_children(self, parent_item, parent_path):
        """Add child items (files and folders) to the parent item."""
        try:
            # Get all items in the directory
            items = os.listdir(parent_path)

            # Add folders first
            for name in sorted(items):
                path = os.path.join(parent_path, name)

                if os.path.isdir(path):
                    item = QStandardItem(name)
                    item.setData(path, Qt.ItemDataRole.UserRole)
                    parent_item.appendRow(item)

                    # Recursively add children of this folder
                    self._add_children(item, path)

            # Then add files
            for name in sorted(items):
                path = os.path.join(parent_path, name)

                if os.path.isfile(path):
                    item = QStandardItem(name)
                    item.setData(path, Qt.ItemDataRole.UserRole)
                    parent_item.appendRow(item)

        except Exception as e:
            print(f"Error populating directory {parent_path}: {e}")

    def get_selected_path(self):
        """Get the path of the currently selected item."""
        indexes = self.tree_view.selectedIndexes()
        if indexes:
            index = indexes[0]
            item = self.model.itemFromIndex(index)
            return item.data(Qt.ItemDataRole.UserRole)
        return None

    def is_dir(self, index):
        """Check if the item at index is a directory."""
        item = self.model.itemFromIndex(index)
        path = item.data(Qt.ItemDataRole.UserRole)
        return os.path.isdir(path)

    def _on_item_clicked(self, index):
        """Handle item click event."""
        if not self.is_dir(index):
            # It's a file, emit signal with file path
            item = self.model.itemFromIndex(index)
            file_path = item.data(Qt.ItemDataRole.UserRole)
            self.fileSelected.emit(file_path)

    def _on_item_double_clicked(self, index):
        """Handle item double-click event."""
        if self.is_dir(index):
            # Toggle expand/collapse for directories
            if self.tree_view.isExpanded(index):
                self.tree_view.collapse(index)
            else:
                self.tree_view.expand(index)

    def _show_context_menu(self, position):
        """Show context menu for file operations."""
        index = self.tree_view.indexAt(position)
        if not index.isValid():
            return

        item = self.model.itemFromIndex(index)
        path = item.data(Qt.ItemDataRole.UserRole)
        is_dir = os.path.isdir(path)

        # Create context menu
        menu = QMenu()

        if is_dir:
            # Directory operations
            new_file_action = menu.addAction("New File")
            new_folder_action = menu.addAction("New Folder")
            menu.addSeparator()

        rename_action = menu.addAction("Rename")
        delete_action = menu.addAction("Delete")

        # Show the menu and get selected action
        action = menu.exec(self.tree_view.viewport().mapToGlobal(position))

        if action is None:
            return

        # Handle action
        if is_dir and action == new_file_action:
            self.create_new_file(parent_dir=path)
        elif is_dir and action == new_folder_action:
            self.create_new_folder(parent_dir=path)
        elif action == rename_action:
            self.rename_selected(index)
        elif action == delete_action:
            self.delete_selected(index)

    def create_new_file(self, parent_dir=None):
        """Create a new file."""
        # Determine parent directory
        if parent_dir is None:
            indexes = self.tree_view.selectedIndexes()
            if indexes:
                item = self.model.itemFromIndex(indexes[0])
                path = item.data(Qt.ItemDataRole.UserRole)
                if os.path.isdir(path):
                    parent_dir = path
                else:
                    # If a file is selected, use its directory
                    parent_dir = os.path.dirname(path)
            else:
                parent_dir = self.current_project_path

        # Make sure parent_dir is actually a string path, not a boolean
        if not isinstance(parent_dir, (str, bytes, os.PathLike)):
            parent_dir = self.current_project_path

        # Get file name from user
        name, ok = QInputDialog.getText(
            self,
            "New File",
            "Enter file name:",
            text=""
        )

        if not ok or not name:
            return

        # Create empty file
        file_path = os.path.join(parent_dir, name)

        try:
            # Check if file already exists
            if os.path.exists(file_path):
                reply = QMessageBox.question(
                    self,
                    "File Exists",
                    f"File {name} already exists. Overwrite?",
                    QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
                )
                if reply != QMessageBox.StandardButton.Yes:
                    return

            # Create the file with default Python template if it's a Python file
            with open(file_path, 'w') as f:
                if name.endswith('.py'):
                    f.write(f'''"""
PyDE - Python Development Environment

Created: {time.strftime("%Y-%m-%d")}
"""

def main():
    """Main function."""
    print("Hello, world!")

if __name__ == "__main__":
    main()
''')

            # Notify of change
            self.fileStructureChanged.emit()
            # Refresh the view
            self.refresh()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to create file: {str(e)}")

    def create_new_folder(self, parent_dir=None):
        """Create a new folder."""
        # Determine parent directory
        if parent_dir is None:
            indexes = self.tree_view.selectedIndexes()
            if indexes:
                item = self.model.itemFromIndex(indexes[0])
                path = item.data(Qt.ItemDataRole.UserRole)
                if os.path.isdir(path):
                    parent_dir = path
                else:
                    # If a file is selected, use its directory
                    parent_dir = os.path.dirname(path)
            else:
                parent_dir = self.current_project_path

        # Make sure parent_dir is actually a string path, not a boolean
        if not isinstance(parent_dir, (str, bytes, os.PathLike)):
            parent_dir = self.current_project_path

        # Get folder name from user
        name, ok = QInputDialog.getText(
            self,
            "New Folder",
            "Enter folder name:",
            text=""
        )

        if not ok or not name:
            return

        # Create folder
        folder_path = os.path.join(parent_dir, name)

        try:
            # Check if folder already exists
            if os.path.exists(folder_path):
                reply = QMessageBox.question(
                    self,
                    "Folder Exists",
                    f"Folder {name} already exists. Continue?",
                    QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
                )
                if reply != QMessageBox.StandardButton.Yes:
                    return

            # Create the directory
            os.makedirs(folder_path, exist_ok=True)

            # Notify of change
            self.fileStructureChanged.emit()
            # Refresh the view
            self.refresh()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to create folder: {str(e)}")

    def rename_selected(self, index=None):
        """Rename the selected file or folder."""
        if index is None:
            indexes = self.tree_view.selectedIndexes()
            if not indexes:
                return
            index = indexes[0]

        item = self.model.itemFromIndex(index)
        old_path = item.data(Qt.ItemDataRole.UserRole)
        old_name = os.path.basename(old_path)
        parent_dir = os.path.dirname(old_path)

        # Get new name from user
        new_name, ok = QInputDialog.getText(
            self,
            "Rename",
            "Enter new name:",
            text=old_name
        )

        if not ok or not new_name or new_name == old_name:
            return

        new_path = os.path.join(parent_dir, new_name)

        try:
            # Rename the file or directory
            os.rename(old_path, new_path)

            # Notify of change
            self.fileStructureChanged.emit()
            # Refresh the view
            self.refresh()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to rename: {str(e)}")

    def delete_selected(self, index=None):
        """Delete the selected file or folder."""
        if index is None:
            indexes = self.tree_view.selectedIndexes()
            if not indexes:
                return
            index = indexes[0]

        item = self.model.itemFromIndex(index)
        path = item.data(Qt.ItemDataRole.UserRole)
        is_dir = os.path.isdir(path)

        # Ask for confirmation
        item_type = "folder" if is_dir else "file"
        reply = QMessageBox.question(
            self,
            f"Delete {item_type.capitalize()}",
            f"Are you sure you want to delete this {item_type}?\n{os.path.basename(path)}",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if reply != QMessageBox.StandardButton.Yes:
            return

        try:
            # Delete the file or directory
            if is_dir:
                shutil.rmtree(path)
            else:
                os.remove(path)

            # Notify of change
            self.fileStructureChanged.emit()
            # Refresh the view
            self.refresh()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to delete: {str(e)}")

    def refresh(self):
        """Refresh the file tree."""
        # Re-populate the model to reflect file system changes
        if self.current_project_path:
            self._populate_model(self.current_project_path)