# RIDE - Ruby Integrated Development Environment

RIDE is a lightweight, beginner-friendly integrated development environment specifically designed for Ruby programming. It provides a clean, modern interface that makes learning and working with Ruby straightforward and enjoyable.

## Features

### Core Features
- **Ruby-centric code editor** with syntax highlighting and line numbers
- **Project-based organization** for your Ruby code
- **Integrated terminal** with Ruby IRB support
- **One-click execution** of Ruby scripts
- **Code templates** for common Ruby patterns
- **Dark theme** for comfortable coding sessions
- **Helper file support** for code reuse and modular programming

### Search & Navigation
- **Inline search** (Ctrl+F) with VS Code-style search bar
- **Find and replace** (Ctrl+H) with advanced options
- **Global search** (Ctrl+Shift+F) across all project files
- **Real-time match highlighting** and navigation
- **Search options**: Case sensitive, whole word, regex support
- **Multi-threaded file searching** for performance

### Development Tools
- **Debug panel** with variable tracking and code analysis
- **Data files manager** for working with CSV, JSON, and text files
- **Tutorial system** for learning Ruby programming
- **Settings customization** with theme support
- **File browser** with project navigation

## Requirements

- **Python 3.8+** to run the IDE application
- **PyQt6** for the user interface components
- **Ruby** installed on your system
- **IRB** (Interactive Ruby Shell) for terminal integration

## Installation

1. Ensure you have Python 3.8 or newer installed
2. Install the required Python packages:
   ```
   pip install -r requirements.txt
   ```
3. Make sure Ruby is installed on your system
4. Launch RIDE:
   ```
   python ride.py
   ```

## Getting Started

1. When you first open RIDE, you'll be presented with the welcome screen
2. Create a new project or select an existing one
3. Create a new Ruby file (files automatically use the `.rb` extension)
4. Write your Ruby code in the editor
5. Click the "Run Code" button to execute your script
6. View the output in the results panel

## Search Functionality

RIDE provides comprehensive search capabilities to help you navigate and modify your code efficiently:

### Inline Search (Ctrl+F)
- **VS Code-style search bar** appears at the top of the editor
- **Real-time highlighting** of all matches as you type
- **Match counter** shows current position and total matches
- **Navigation arrows** for jumping between matches
- **Search options**: Toggle case sensitivity, whole word matching, and regex patterns

### Find and Replace (Ctrl+H)
- **Dedicated dialog** for find and replace operations
- **Replace current** selection or **replace all** occurrences
- **Preview functionality** to see changes before applying
- **Advanced options** including regex support for complex patterns

### Global Search (Ctrl+Shift+F)
- **Search across all files** in your current project
- **Multi-threaded searching** for fast results even in large projects
- **Results tree view** showing files, line numbers, and match context
- **File preview pane** displays surrounding code for context
- **Click to navigate** directly to any match in your project
- **Supports multiple file types**: Ruby (.rb), text (.txt), markdown (.md), JSON (.json), YAML (.yml/.yaml)

### Search Options
All search tools support:
- **Case sensitive matching** for precise searches
- **Whole word matching** to avoid partial matches
- **Regular expressions** for complex pattern matching
- **Real-time results** with instant feedback

## Keyboard Shortcuts

### File Operations
- **Ctrl+S**: Save file
- **Ctrl+Shift+S**: Save as
- **F5**: Run the current file
- **F6**: Run in terminal
- **Ctrl+\`**: Toggle terminal

### Search & Navigation
- **Ctrl+F**: Open inline search in current editor
- **Ctrl+H**: Open find and replace dialog
- **Ctrl+Shift+F**: Open global search across project files
- **F3**: Find next match
- **Shift+F3**: Find previous match
- **Enter**: Find next (in search widgets)
- **Shift+Enter**: Find previous (in search widgets)
- **Escape**: Close search widgets

### Code Editing
- **Tab**: Indent code
- **Shift+Tab**: Dedent code
- **Ctrl+Shift+D**: Toggle debug panel

## For Educators

RIDE is designed with beginners in mind, making it an excellent tool for teaching Ruby programming. The simplified interface eliminates distractions while providing all essential features needed for learning.

### Educational Benefits
- **Beginner-friendly interface** that doesn't overwhelm new programmers
- **Comprehensive search tools** help students navigate and understand code structure
- **Project organization** teaches good development practices from the start
- **Integrated debugging tools** help students learn troubleshooting skills
- **Code templates** provide examples of Ruby best practices
- **Real-time syntax highlighting** helps students learn Ruby syntax visually

### Teaching Features
- **Global search** allows instructors to quickly find examples across course materials
- **Helper files** encourage modular programming and code reuse concepts
- **Debug panel** helps students understand program flow and variable states
- **Terminal integration** provides hands-on experience with Ruby's interactive shell

## License

RIDE is open-source software available under the MIT license.