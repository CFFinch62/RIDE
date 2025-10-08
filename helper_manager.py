import json
import os
from pathlib import Path
import shutil

class HelperManager:
    def __init__(self):
        self.helpers_dir = Path("helpers")
        self.helpers_dir.mkdir(exist_ok=True)
        self.shared_helpers_dir = Path("helpers/shared")
        self.shared_helpers_dir.mkdir(exist_ok=True)
        self.user_helpers_dir = Path("helpers/user")
        self.user_helpers_dir.mkdir(exist_ok=True)
        self.initialize_shared_helpers()
        
    def initialize_shared_helpers(self):
        """Copy default helper files to shared folder if they don't exist there."""
        for helper_file in self.helpers_dir.glob("*.rb"):
            if helper_file.is_file() and helper_file.name not in ["README.md", "helpers.md"]:
                shared_file = self.shared_helpers_dir / helper_file.name
                if not shared_file.exists():
                    shutil.copy(helper_file, shared_file)
    
    def get_helper_files(self, project_path):
        """Get all helper files for a specific project."""
        project_helpers_dir = Path(project_path) / "helpers"
        project_helpers_dir.mkdir(exist_ok=True)
        
        helpers = []
        # Add project specific helper files
        for file_path in project_helpers_dir.glob("*.rb"):
            helpers.append((file_path.name, str(file_path)))
            
        return helpers
    
    def save_helper_file(self, filename, content, project_path=None):
        """Save a helper file to the appropriate directory."""
        try:
            if project_path:
                # Save to project-specific helpers folder
                project_helpers_dir = Path(project_path) / "helpers"
                project_helpers_dir.mkdir(exist_ok=True)
                file_path = project_helpers_dir / filename
            else:
                # Save to user shared helpers folder
                file_path = self.user_helpers_dir / filename
                
            with open(file_path, 'w') as f:
                f.write(content)
            return True
        except Exception as e:
            print(f"Error saving helper file: {e}")
            return False
            
    def load_helper_file(self, file_path):
        """Load a helper file's content."""
        try:
            with open(file_path, 'r') as f:
                return f.read()
        except Exception as e:
            print(f"Error loading helper file: {e}")
            return ""
            
    def delete_helper_file(self, file_path):
        """Delete a helper file."""
        try:
            Path(file_path).unlink()
            return True
        except Exception as e:
            print(f"Error deleting helper file: {e}")
            return False
            
    def get_shared_helper_files(self):
        """Get all shared helper files."""
        helpers = []
        
        # Add built-in shared helpers
        for file_path in self.shared_helpers_dir.glob("*.rb"):
            helpers.append((file_path.name, str(file_path)))
            
        # Add user shared helpers
        for file_path in self.user_helpers_dir.glob("*.rb"):
            helpers.append((file_path.name, str(file_path)))
            
        return helpers
            
    def test_helper_function(self, file_path, function_name, args_string):
        """
        Test a helper function with specified arguments.
        Returns a tuple (result, error) where either result or error is None.
        """
        try:
            # Create a temporary file with test code
            temp_dir = Path("temp")
            temp_dir.mkdir(exist_ok=True)
            test_file = temp_dir / "helper_test.rb"
            
            # Parse args string - simple parser 
            args = args_string.strip()
            
            # Create test file content
            test_content = f"""
# Load the helper file
require_relative '../{os.path.relpath(file_path)}'

# Call the function with arguments
puts {function_name}({args})
            """
            
            with open(test_file, 'w') as f:
                f.write(test_content)
                
            # Run the test file and capture output
            import subprocess
            result = subprocess.run(['ruby', str(test_file)], 
                                   capture_output=True, 
                                   text=True)
                                   
            if result.returncode == 0:
                return (result.stdout.strip(), None)
            else:
                return (None, result.stderr.strip())
                
        except Exception as e:
            return (None, str(e))
        finally:
            # Clean up
            if 'test_file' in locals() and test_file.exists():
                test_file.unlink() 