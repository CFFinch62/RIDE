# RIDE Assignments and Projects

This document outlines the assignments and projects for the RIDE curriculum module, providing detailed requirements, objectives, and assessment criteria for each.

## Module 1 Assignment: Text Analysis Tool

**Objective:** Create a text analysis tool that demonstrates understanding of Ruby fundamentals, methods, control structures, and Ruby's string processing capabilities.

**Requirements:**
1. Create a text analysis tool that:
   - Processes text from files and/or direct user input
   - Provides various text statistics:
     - Word count (total and unique)
     - Character count (with and without spaces)
     - Sentence and paragraph counts
     - Average word/sentence length
     - Most common words (with frequency)
   - Implements text manipulation features:
     - Case conversion (upper/lower/title case)
     - Search and replace functionality
     - Text formatting options
   - Features a command-line interface with multiple options and help text
   - Handles errors gracefully (file not found, invalid input, etc.)

**Expected Ruby Elements:**
- String methods and manipulation
- File I/O for reading text files
- Array and Hash usage for data analysis
- Control structures for processing logic
- Methods for modular functionality
- Command-line argument parsing
- Error handling

**Submission Requirements:**
- Complete Ruby source file(s) (.rb extension)
- Brief explanation of your approach and features
- Sample text files for testing
- Screenshots showing execution with different options

**Grading Rubric:**
- Functionality (40%): Tool works as specified with all required features
- Code Quality (35%): Well-structured, readable Ruby code following conventions
- Error Handling (25%): Properly handles edge cases and invalid inputs

## Module 2 Assignment: Object-Oriented Simulation System

**Objective:** Create an object-oriented simulation system that demonstrates understanding of Ruby classes, inheritance, modules, and object-oriented design principles.

**Requirements:**
1. Create a simulation system that models a real-world domain:
   - Environment simulation (ecosystem, business, transportation, etc.)
   - Design a class hierarchy with at least three levels of inheritance
   - Implement at least five different classes with proper relationships
   - Use modules to share functionality across different class branches
   - Create a simulation that demonstrates object interactions over time
2. Technical requirements:
   - Proper encapsulation with appropriate method visibility
   - Polymorphism through method overriding
   - Class and instance methods where appropriate
   - Duck typing and/or interface implementations
   - Meaningful class relationships (is-a and has-a)

**Expected Ruby Elements:**
- Class definitions and inheritance
- Module creation and inclusion
- Instance and class methods/variables
- Constructor methods (initialize)
- Method visibility (public, private, protected)
- Object instantiation and interaction
- Self-reference and super calls

**Submission Requirements:**
- Complete Ruby source file(s) (.rb extension)
- UML-style class diagram showing relationships
- Design document explaining OOP design decisions
- Screenshots/output showing simulation execution

**Grading Rubric:**
- OOP Design (40%): Well-structured class hierarchy with proper relationships
- Implementation (35%): Correct implementation of OOP principles
- Simulation Logic (25%): Coherent simulation demonstrating object interactions

## Module 3 Assignment: Data Processing Application

**Objective:** Create a data processing application that demonstrates understanding of Ruby collections, blocks, iterators, and functional programming patterns.

**Requirements:**
1. Create a data processing application that:
   - Loads data from multiple sources (CSV files, JSON, user input)
   - Implements advanced data transformations using blocks and enumerables:
     - Filtering and selection
     - Mapping and transformation
     - Reduction and aggregation
     - Sorting and grouping
   - Provides analysis and reporting features:
     - Statistical calculations
     - Data visualization (text-based charts/tables)
     - Comparative analysis
   - Uses appropriate data structures for different operations
   - Implements at least one custom enumerable object

**Expected Ruby Elements:**
- Array and Hash collections
- Enumerable module usage
- Block syntax (both {} and do..end forms)
- Iterators (each, map, select, reduce, etc.)
- Procs and lambdas
- Method chaining
- Custom enumerable implementation
- File I/O for data sources

**Submission Requirements:**
- Complete Ruby source file(s) (.rb extension)
- Sample data files for processing
- Documentation of data processing features
- Screenshots showing execution with different datasets

**Grading Rubric:**
- Data Processing (40%): Correct and efficient data transformations
- Block Usage (35%): Effective use of blocks and enumerable methods
- Code Quality (25%): Well-structured, readable code with appropriate patterns

## Module 4 Final Project: Comprehensive Ruby Application

**Objective:** Create a comprehensive Ruby application that demonstrates mastery of all key Ruby concepts including OOP, project organization, file I/O, testing, and Ruby best practices.

**Project Options (choose one):**

### Option 1: Content Management System

Create a CMS that:
- Manages different types of content (articles, pages, media)
- Implements user authentication and authorization
- Provides content creation, editing, and publishing workflows
- Features search and categorization functionality
- Includes administrative reporting tools

### Option 2: Inventory Management Application

Create an inventory system that:
- Tracks products, stock levels, and transactions
- Manages suppliers and purchase orders
- Implements sales and order processing
- Provides inventory reports and alerts
- Includes data import/export features

### Option 3: Personal Finance Manager

Create a finance application that:
- Tracks income, expenses, and investments
- Categorizes and analyzes spending patterns
- Provides budget planning and monitoring
- Generates financial reports and visualizations
- Includes goal tracking and forecasting

### Option 4: Task Management System

Create a task manager that:
- Organizes projects, tasks, and subtasks
- Implements due dates, priorities, and statuses
- Provides team member assignment and collaboration
- Features progress tracking and reporting
- Includes notification and reminder systems

### Option 5: Educational Game

Create an educational game that:
- Teaches a specific subject through gameplay
- Implements progressive difficulty levels
- Tracks player progress and learning
- Provides feedback and assessment
- Includes content management for educators

**Required Technical Elements:**
1. Object-oriented design with appropriate class relationships
2. Project organization following Ruby conventions
3. File I/O for data persistence
4. Error handling and input validation
5. At least 10 classes with clear responsibilities
6. Use of modules for shared functionality
7. Command-line or text-based interface
8. Basic testing for critical functionality

**Submission Requirements:**
- Complete Ruby source files (.rb extension)
- Project organization documentation
- User guide or README
- Class diagram showing application architecture
- Test cases and documentation
- Screenshots demonstrating key functionality

**Grading Rubric:**
- Functionality (30%): Application meets all requirements and works reliably
- Architecture (30%): Well-designed class structure and code organization
- Code Quality (20%): Follows Ruby best practices and conventions
- User Experience (20%): Intuitive interface with robust error handling

## Challenge Extensions (Optional)

For students seeking additional challenge, the following extensions can be applied to any assignment:

1. **Advanced Ruby Features:**
   - Meta-programming techniques
   - Domain Specific Language (DSL) creation
   - Advanced module techniques (prepend, refinements)
   - Concurrency with threads or fibers

2. **External Integration:**
   - Web APIs or services
   - Database integration
   - External library usage
   - System command integration

3. **Testing and Quality:**
   - Comprehensive test suite
   - Documentation generation
   - Code quality metrics
   - Performance optimization

4. **User Interface Enhancement:**
   - Rich command-line interface
   - Text-based UI framework
   - Configuration and customization options
   - Accessibility features

Challenge extensions can earn up to 10% bonus points on any assignment.

## Submission Guidelines

For all assignments:

1. Use proper file naming convention: `[StudentName]_RIDE_Module[Number].[extension]`
2. Include a header comment block with:
   - Your name
   - Assignment name
   - Date
   - Brief description of program
3. Comment your code appropriately:
   - Class and method descriptions
   - Complex logic explanations
   - Follow YARD or RDoc conventions
4. Ensure your code follows Ruby style conventions (indentation, naming, etc.)

---

© 2025 Chuck Finch - Fragillidae Software
