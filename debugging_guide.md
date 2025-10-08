# RIDE Debugging Guide

## Overview

RIDE (Ruby Integrated Development Environment) now includes powerful debugging features to help you identify and fix issues in your Ruby code. This guide provides detailed information on how to use these features effectively.

## Console Tab

The Console tab displays program output and execution information.

- **Execution Time**: Shows how long your program took to run
- **File Information**: Displays which file was executed
- **Clear Console**: Removes all output for a fresh start
- **Automatic Display**: Console shows automatically when code is run

## Debug Tab

The Debug tab provides advanced debugging functionality.

### Basic Debug Controls

- **Enable Debug**: Toggle to enable/disable debug output
- **Clear**: Clear all debug messages
- **Save**: Save debug output to a file (HTML or text)
- **Search**: Search within debug output

### Debug Levels

Filter debug messages by level:
- **Debug**: Standard debug information (white)
- **Important**: Critical information (orange)
- **Info**: General information (light green)
- **Error**: Error messages (red)
- **Detail**: Detailed information (gray)
- **Trace**: Execution flow information (blue)

### Timestamps

Enable or disable timestamps for debug messages to track when events occur.

### Variable Inspector

The Variable Inspector at the bottom of the Debug tab tracks variables automatically:
- Shows variables detected in debug output
- Displays current values and last update time
- Groups by variable name for easy tracking

## Ruby-Specific Debugging

### Code Analysis

The Debug tab can analyze your Ruby code and identify:
- **Methods/Functions**: Lists all methods defined in your code
- **Classes**: Identifies class definitions
- **Variables**: Shows variable assignments
- **Output Statements**: Counts puts/print statements

### Debug Code Insertion

Insert debug code directly into your Ruby files:

1. **Add puts Debug**: Add basic debug output
   ```ruby
   puts "DEBUG: "
   ```

2. **Add Object Inspection**: Inspect object contents
   ```ruby
   p my_variable
   ```

3. **Add Variable Tracking**: Track variable values
   ```ruby
   puts "[var] = #{}.inspect"
   ```

4. **Add binding.irb**: Add interactive Ruby debugger breakpoint
   ```ruby
   require 'irb'; binding.irb
   ```

5. **Add Ruby Debugger**: Use Ruby's built-in debugger
   ```ruby
   require 'debug'; debugger
   ```

6. **Add Execution Timer**: Measure execution time
   ```ruby
   start_time = Time.now
   # Code to time goes here
   end_time = Time.now
   puts "Execution time: #{end_time - start_time} seconds"
   ```

## Accessing Debug Features

### Debug Menu

The Debug menu in the main menu bar provides:
- **Toggle Debug Panel**: Show/hide the Debug tab (Ctrl+Shift+D)
- **Ruby Debug Helpers**: Quick access to debug code insertion
- **Analyze Code**: Perform code analysis

### Editor Context Menu

Right-click in the code editor to access:
- **Debug Helpers**: A submenu with all debug code insertion options
- Standard edit options (Cut, Copy, Paste)
- Indent/dedent options

## Tips for Effective Debugging

1. **Use puts Strategically**: Add puts statements at key points in your code to track execution flow and variable values

2. **Variable Tracking**: Use the `[var]` format to make variable values appear in the Variable Inspector

3. **Timestamps**: Enable timestamps when debugging timing-related issues

4. **Save Debug Output**: Save debug output to a file when you need to review it later or share with others

5. **Filter by Level**: Use appropriate debug levels and filter by them to focus on relevant information

6. **Code Analysis**: Run code analysis before debugging to understand the structure of your code

7. **Ruby's Built-in Tools**: Use Ruby's built-in debugging tools like binding.irb for interactive debugging sessions

## Keyboard Shortcuts

- **Ctrl+Shift+D**: Toggle Debug Panel
- **Ctrl+F** (in Debug tab): Focus search box
- **Esc** (in Debug tab): Clear search
- **Ctrl+S** (in Debug tab): Save debug output to file

## Common Debugging Workflows

### Basic Bug Finding

1. Run your code
2. Review Console output for errors
3. Add debug print statements at key points
4. Run again and check variable values

### Advanced Debugging

1. Analyze code using the Debug tab
2. Add strategic debug points
3. Use binding.irb for interactive debugging
4. Track variables in the Variable Inspector
5. Save debug output for later analysis

### Performance Troubleshooting

1. Add execution timers around suspect code
2. Use timestamps in debug output
3. Compare performance of different approaches

---

This guide covers the basics of using RIDE's debugging features. As you become more familiar with these tools, you'll develop your own debugging workflows that work best for your specific needs. 