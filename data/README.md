# Ruby Data Files

This directory contains data files that can be used in your Ruby projects. The IDE provides tools to preview and load these files easily.

## Data Files Feature

The Data Files tab in RIDE allows you to:

1. Browse all available data files in this directory
2. Preview the content of data files
3. Load external data files from anywhere on your system
4. Insert Ruby code to load and process data files

## Supported File Types

The following file types are fully supported:

1. **Text Files (.txt)**
   - Simple text files with one or more lines
   - Common for storing structured data or log files

2. **CSV Files (.csv)**
   - Comma-separated values files
   - Used for tabular data

3. **JSON Files (.json)**
   - JavaScript Object Notation files
   - Used for structured data with hierarchical relationships

4. **XML Files (.xml)**
   - Extensible Markup Language files
   - Used for complex data with a defined schema

## Using Data Files in Your Code

When you select a data file in the Data Files tab, you can click "Insert Data Loading Code" to insert Ruby code that loads the file. The inserted code includes:

1. A function to load the file based on its type
2. Code to process the data appropriately
3. Example usage of the loaded data

### Text File Example

```ruby
# Load text file
def load_text_file(file_path)
  content = []
  File.open(file_path, 'r') do |file|
    file.each_line do |line|
      content << line.chomp
    end
  end
  content
end

# Load and process the data
data = load_text_file('data/words.txt')

# Example: Process each line
data.each do |line|
  puts line
end
```

### CSV File Example

```ruby
# Load CSV file using Ruby's CSV library
require 'csv'

# Load and parse CSV
data = []
CSV.foreach('data/data.csv', headers: true) do |row|
  data << row.to_h
end

# Example: Access data by column name
data.each do |row|
  puts row['column_name']
end
```

### JSON File Example

```ruby
# Load JSON file
require 'json'

# Read and parse JSON file
file = File.read('data/config.json')
data = JSON.parse(file)

# Example: Process the JSON data
puts data['key']
```

### XML File Example

```ruby
# Load XML file using REXML
require 'rexml/document'
include REXML

# Read and parse XML file
file = File.new('data/config.xml')
doc = Document.new(file)

# Example: Process XML elements
doc.elements.each('//element_name') do |element|
  puts element.text
end
```

## Adding Your Own Data Files

You can add your own data files to this directory for them to appear in the Data Files tab. You can also load external data files from anywhere on your system using the "Load External Data File" button in the Data Files tab.

## Best Practices

1. **Performance**: Be careful with large files as they may impact performance
2. **Error Handling**: Add error handling to your data loading code when working with real projects
3. **Path Management**: Be careful with file paths when distributing your code
4. **Encoding**: Consider file encoding when working with non-ASCII characters 