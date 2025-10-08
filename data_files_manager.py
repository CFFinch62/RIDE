import os
import json
import csv
import xml.dom.minidom
from pathlib import Path

class DataFilesManager:
    def __init__(self):
        self.data_dir = Path("data")
        self.data_dir.mkdir(exist_ok=True)
        
    def get_data_files(self, project_path=None):
        """
        Get all available data files.
        
        Args:
            project_path (str, optional): Project path to include project-specific data files
            
        Returns:
            list: List of data file information dictionaries
        """
        data_files = []
        
        # Add all files in the global data directory
        for file_path in self.data_dir.glob("*.*"):
            if file_path.is_file() and file_path.name not in ["README.md"]:
                # Determine file type
                file_type = self._get_file_type(file_path)
                data_files.append({
                    'name': file_path.name,
                    'path': str(file_path),
                    'type': file_type
                })
        
        # If a project path is provided, add files from project's data directory
        if project_path:
            project_data_dir = Path(project_path) / "data"
            if project_data_dir.exists():
                for file_path in project_data_dir.glob("*.*"):
                    if file_path.is_file() and file_path.name not in ["README.md"]:
                        # Determine file type
                        file_type = self._get_file_type(file_path)
                        data_files.append({
                            'name': file_path.name,
                            'path': str(file_path),
                            'type': file_type
                        })
                
        return data_files
    
    def _get_file_type(self, file_path):
        """Determine the type of file based on extension."""
        extension = file_path.suffix.lower()
        
        if extension == '.txt':
            return 'text'
        elif extension == '.csv':
            return 'csv'
        elif extension == '.json':
            return 'json'
        elif extension == '.xml':
            return 'xml'
        else:
            return 'unknown'
    
    def load_file_content(self, file_path, preview=True):
        """
        Load the content of a data file.
        
        Args:
            file_path (str): Path to the data file
            preview (bool): Whether to load a preview or the full file
        
        Returns:
            tuple: (content, file_info)
        """
        path = Path(file_path)
        if not path.exists():
            return "File not found.", {"type": "unknown"}
        
        file_type = self._get_file_type(path)
        file_info = {
            "type": file_type,
            "name": path.name,
            "size": path.stat().st_size,
            "path": str(path)
        }
        
        try:
            # Handle different file types
            if file_type == 'text':
                content = self._load_text_file(path, preview)
            elif file_type == 'csv':
                content = self._load_csv_file(path, preview)
            elif file_type == 'json':
                content = self._load_json_file(path, preview)
            elif file_type == 'xml':
                content = self._load_xml_file(path, preview)
            else:
                # For unknown file types, just load as text
                content = self._load_text_file(path, preview)
                
            return content, file_info
        except Exception as e:
            return f"Error loading file: {str(e)}", file_info
    
    def _load_text_file(self, file_path, preview=True):
        """Load a text file."""
        with open(file_path, 'r', encoding='utf-8', errors='replace') as f:
            if preview:
                # Read first 100 lines for preview
                lines = []
                for i, line in enumerate(f):
                    if i >= 100:
                        lines.append("...\n(Content truncated for preview)")
                        break
                    lines.append(line)
                return ''.join(lines)
            else:
                return f.read()
    
    def _load_csv_file(self, file_path, preview=True):
        """Load a CSV file."""
        with open(file_path, 'r', encoding='utf-8', errors='replace') as f:
            # Try to detect delimiter
            sample = f.read(1024)
            f.seek(0)
            
            # Check common delimiters
            delimiters = [',', ';', '\t', '|']
            delimiter = ','  # Default
            max_count = 0
            
            for d in delimiters:
                count = sample.count(d)
                if count > max_count:
                    max_count = count
                    delimiter = d
            
            # Read CSV with detected delimiter
            reader = csv.reader(f, delimiter=delimiter)
            
            if preview:
                # Show first 50 rows
                rows = []
                for i, row in enumerate(reader):
                    if i >= 50:
                        rows.append(["...", "..."])
                        break
                    rows.append(row)
                
                # Format as text for display
                result = []
                for row in rows:
                    result.append(delimiter.join(row))
                return '\n'.join(result)
            else:
                # Return all rows
                rows = list(reader)
                result = []
                for row in rows:
                    result.append(delimiter.join(row))
                return '\n'.join(result)
    
    def _load_json_file(self, file_path, preview=True):
        """Load a JSON file."""
        with open(file_path, 'r', encoding='utf-8', errors='replace') as f:
            data = json.load(f)
            pretty_json = json.dumps(data, indent=2)
            
            if preview and len(pretty_json) > 10000:
                # Truncate for preview
                return pretty_json[:10000] + "\n...\n(Content truncated for preview)"
            return pretty_json
    
    def _load_xml_file(self, file_path, preview=True):
        """Load an XML file."""
        dom = xml.dom.minidom.parse(str(file_path))
        pretty_xml = dom.toprettyxml(indent="  ")
        
        if preview and len(pretty_xml) > 10000:
            # Truncate for preview
            return pretty_xml[:10000] + "\n...\n(Content truncated for preview)"
        return pretty_xml
    
    def generate_loading_code(self, file_info):
        """
        Generate Ruby code to load a data file.
        
        Args:
            file_info (dict): Information about the file
            
        Returns:
            str: Ruby code to load the file
        """
        file_path = file_info['path']
        file_type = file_info['type']
        
        # Create relative path for portability
        data_dir = os.path.abspath(self.data_dir)
        file_abs_path = os.path.abspath(file_path)
        
        if file_abs_path.startswith(data_dir):
            # File is in the data directory
            rel_path = os.path.relpath(file_abs_path, os.getcwd())
            file_path = rel_path.replace('\\', '/')
        
        if file_type == 'text':
            return self._generate_text_loading_code(file_path)
        elif file_type == 'csv':
            return self._generate_csv_loading_code(file_path)
        elif file_type == 'json':
            return self._generate_json_loading_code(file_path)
        elif file_type == 'xml':
            return self._generate_xml_loading_code(file_path)
        else:
            # Default to text loading for unknown types
            return self._generate_text_loading_code(file_path)
    
    def _generate_text_loading_code(self, file_path):
        """Generate code to load a text file."""
        return f'''# Load text file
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
data = load_text_file('{file_path}')

# Example: Process each line
data.each do |line|
  puts line
end
'''
    
    def _generate_csv_loading_code(self, file_path):
        """Generate code to load a CSV file."""
        return f'''# Load CSV file using Ruby's CSV library
require 'csv'

# Load and parse CSV
data = []
CSV.foreach('{file_path}', headers: true) do |row|
  data << row.to_h
end

# Example: Access data by column name
data.each do |row|
  # Replace 'column_name' with actual column name from your CSV
  # puts row['column_name']
  puts row.inspect
end
'''
    
    def _generate_json_loading_code(self, file_path):
        """Generate code to load a JSON file."""
        return f'''# Load JSON file
require 'json'

# Read and parse JSON file
file = File.read('{file_path}')
data = JSON.parse(file)

# Example: Process the JSON data
puts data.inspect
'''
    
    def _generate_xml_loading_code(self, file_path):
        """Generate code to load an XML file."""
        return f'''# Load XML file using REXML
require 'rexml/document'
include REXML

# Read and parse XML file
file = File.new('{file_path}')
doc = Document.new(file)

# Example: Process XML elements
doc.elements.each('//element_name') do |element|
  # Replace 'element_name' with actual element name from your XML
  # puts element.text
  puts element.inspect
end
''' 