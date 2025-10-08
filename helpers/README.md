# Helper Files Guide

Helper files are a powerful feature that allows you to organize your code and create reusable functions for your Ruby projects. This guide explains how to create, edit, and use helper files effectively.

## Helper File Structure

Helper files in RIDE are organized in three tiers:

1. **Built-in Shared Helpers** (`helpers/shared/`) - Pre-defined helper files that come with RIDE
2. **User Shared Helpers** (`helpers/user/`) - Your own reusable helpers that you want to share across projects
3. **Project-specific Helpers** (`projects/<project_name>/helpers/`) - Helpers specific to one project

## Creating Helper Files

1. Select a project in the Project Browser
2. Go to the "Helper Files" tab
3. Click the "Add Helper File" button
4. Enter a filename (e.g., `helpers.rb`, `math_utils.rb`, etc.)
5. The file will be created with a template

## Basic Example

Here's a simple example of a helper file (`helpers.rb`) with two related functions:

```ruby
# Helper functions for Ruby Project

def is_prime?(n)
  # Check if a number is prime
  return false if n < 2
  (2..Math.sqrt(n).to_i).each do |i|
    return false if n % i == 0
  end
  true
end

def greatest_prime_factor(n)
  # Find the greatest prime factor of a number
  largest = 1
  (2..Math.sqrt(n).to_i).each do |i|
    if n % i == 0 && is_prime?(i)
      largest = i
    end
  end
  largest
end
```

## Using Helper Functions

You can use helper functions in your main project code in several ways:

### 1. Standard Ruby require
```ruby
require_relative 'helpers/helper_file'

def main
  number = 600851475143
  if is_prime?(number)
    puts number
  else
    puts greatest_prime_factor(number)
  end
end

main if __FILE__ == $PROGRAM_NAME
```

## Helper Files Working Together

Helper files can require other helper files. For example, you could split the above functions into two files:

`primes.rb`:
```ruby
def is_prime?(n)
  # Check if a number is prime
  return false if n < 2
  (2..Math.sqrt(n).to_i).each do |i|
    return false if n % i == 0
  end
  true
end
```

`factors.rb`:
```ruby
require_relative 'primes'

def greatest_prime_factor(n)
  # Find the greatest prime factor of a number
  largest = 1
  (2..Math.sqrt(n).to_i).each do |i|
    if n % i == 0 && is_prime?(i)
      largest = i
    end
  end
  largest
end
```

## Sharing Helper Files

To share a helper file across multiple projects:
1. Create a helpful utility in a project-specific helper
2. Choose "Save Helper File" to save it
3. In other projects, use "Load Helper File" to import it

## Testing Helper Functions

You can test your helper functions using the "Test Helper Function" button:

1. Select the helper file containing the function
2. Click "Test Helper Function"
3. Enter the function name
4. Enter arguments (e.g., `42`, `'hello'`, `arg1: 1, arg2: 2`)
5. View the result or error message

## Best Practices

1. **Organization**: Group related functions together in helper files
2. **Documentation**: Include comments explaining what each function does
3. **Naming**: Use clear, descriptive names for functions and files (use Ruby's `snake_case` convention)
4. **Testing**: Test helper functions independently before using them in your project
5. **Reusability**: Write helper functions to be reusable across different problems

## Common Use Cases

1. **Mathematical Functions**:
   - Prime number checks
   - Greatest common divisor
   - Factorial calculations
   - Number theory utilities

2. **String Operations**:
   - Palindrome checks
   - String permutations
   - Character counting

3. **Data Structures**:
   - Custom data structures
   - Tree/graph operations
   - Sorting algorithms

4. **File Operations**:
   - Data file parsing
   - Input validation
   - Output formatting

Remember: Helper files are there to make your life easier. Use them to organize your code and avoid repeating common operations across different projects. 