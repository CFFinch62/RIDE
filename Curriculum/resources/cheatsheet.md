# Ruby Syntax Reference - RIDE Curriculum

## Overview
This cheatsheet provides a quick reference for Ruby syntax used in the RIDE curriculum. Ruby is an elegant, fully object-oriented programming language known for its readability and expressiveness.

## Basic Structure

### Program Structure
```ruby
# Program Name
# Description of what the program does

# Variable declarations
# Main program logic
```

### Comments
```ruby
# Single line comment
=begin
  Multi-line comment
  block
=end
```

## Variables and Data Types

### Variable Declaration
```ruby
variable_name = value
```

### Common Data Types
- `Integer` - Whole numbers
- `Float` - Decimal numbers
- `String` - Text
- `Boolean` - True/False
- `Array` - Ordered collections
- `Hash` - Key-value pairs
- `Symbol` - Immutable identifiers
- `Nil` - Null/undefined value

### Variable Assignment
```ruby
number = 42
price = 19.99
name = "John"
flag = true
my_array = []
my_hash = {}
```

## Input and Output

### Input
```ruby
input = gets.chomp           # Read a line
number = gets.chomp.to_i     # Read a number
float = gets.chomp.to_f      # Read a float
```

### Output
```ruby
puts "Hello, World!"
puts "The result is: #{result}"
print "No newline: #{value}"
```

### Formatted Output
```ruby
puts "Price: %.2f" % price
puts "Name: %s, Age: %d" % [name, age]
puts "Name: #{name}, Age: #{age}"
```

## Control Structures

### If Statements
```ruby
if condition
  # statements
end
```

### If-Else Statements
```ruby
if condition
  # statements
else
  # statements
end
```

### If-Else If-Else
```ruby
if condition1
  # statements
elsif condition2
  # statements
else
  # statements
end
```

### Unless Statements
```ruby
unless condition
  # statements
end
```

### Case Statements
```ruby
case variable
when value1
  # statements
when value2
  # statements
else
  # statements
end
```

## Loops

### For Loops
```ruby
# Numeric for loop
for i in 1..10
  # statements
end

# Array iteration
for item in array
  # statements
end
```

### While Loops
```ruby
while condition
  # statements
end
```

### Until Loops
```ruby
until condition
  # statements
end
```

### Loop Methods
```ruby
# Each iterator
array.each do |item|
  # statements
end

# Times iterator
10.times do |i|
  # statements
end

# Upto iterator
1.upto(10) do |i|
  # statements
end

# Downto iterator
10.downto(1) do |i|
  # statements
end
```

## Arrays

### Array Creation
```ruby
array = [1, 2, 3, 4, 5]
array = Array.new(5, 0)      # [0, 0, 0, 0, 0]
array = (1..10).to_a         # Range to array
```

### Array Access
```ruby
value = array[0]             # First element
value = array[-1]            # Last element
value = array[1..3]          # Slice
```

### Array Operations
```ruby
array.push(value)            # Add to end
array << value               # Shovel operator
array.unshift(value)         # Add to beginning
array.pop                    # Remove from end
array.shift                  # Remove from beginning
array.insert(index, value)   # Insert at position
array.delete_at(index)       # Delete at position
array.length                 # Get length
array.size                   # Get size
array.empty?                 # Check if empty
```

## Hashes

### Hash Creation
```ruby
hash = {"name" => "John", "age" => 25}
hash = {name: "John", age: 25}        # Symbol keys
hash = Hash.new(0)                    # Default value
```

### Hash Access
```ruby
value = hash["name"]
value = hash[:name]                   # Symbol key
value = hash.fetch("name", "default") # With default
```

### Hash Operations
```ruby
hash["key"] = value                   # Set value
hash.delete("key")                    # Delete key
hash.keys                             # Get all keys
hash.values                           # Get all values
hash.has_key?("key")                  # Check if key exists
hash.has_value?(value)                # Check if value exists
```

## Functions and Methods

### Method Definition
```ruby
def method_name(parameter1, parameter2)
  # statements
  return value
end

# Default parameters
def method_name(parameter1, parameter2 = "default")
  # statements
end

# Variable arguments
def method_name(*args)
  # statements
end
```

### Method Call
```ruby
result = method_name(arg1, arg2)
method_name(arg1, arg2)  # No return value needed
```

### Block Parameters
```ruby
def method_with_block
  yield if block_given?
end

method_with_block { puts "Hello" }
method_with_block do
  puts "Hello"
end
```

## String Operations

### String Length
```ruby
length = string.length
length = string.size
```

### String Concatenation
```ruby
full_name = first_name + " " + last_name
full_name = "#{first_name} #{last_name}"  # Interpolation
```

### String Methods
```ruby
upper = string.upcase
lower = string.downcase
capitalized = string.capitalize
reversed = string.reverse
substring = string[1, 3]              # Slice
substring = string[1..3]              # Range
replaced = string.gsub("old", "new")  # Global substitute
```

### String Comparison
```ruby
if string1 == string2
  # strings are equal
end

if string1 < string2
  # string1 comes before string2
end
```

## Mathematical Operations

### Basic Operators
- `+` Addition
- `-` Subtraction
- `*` Multiplication
- `/` Division
- `%` Modulo (remainder)
- `**` Exponentiation
- `-` Unary minus

### Mathematical Methods
```ruby
abs = number.abs                       # Absolute value
floor = number.floor                   # Floor
ceil = number.ceil                     # Ceiling
sqrt = Math.sqrt(number)               # Square root
random = rand                          # Random number (0-1)
random = rand(max)                     # Random number (0-max)
random = rand(min..max)                # Random number in range
max = [a, b, c].max                    # Maximum
min = [a, b, c].min                    # Minimum
```

## Logical Operators

### Comparison Operators
- `==` Equal to
- `!=` Not equal to
- `<` Less than
- `>` Greater than
- `<=` Less than or equal to
- `>=` Greater than or equal to
- `<=>` Spaceship operator

### Logical Operators
- `&&` or `and` Logical AND
- `||` or `or` Logical OR
- `!` or `not` Logical NOT

### Truth Values
- `false` and `nil` are false
- Everything else is true (including 0 and "")

## File Operations

### File Reading
```ruby
File.open("filename.txt", "r") do |file|
  content = file.read
end

# Read lines
File.readlines("filename.txt").each do |line|
  puts line.chomp
end
```

### File Writing
```ruby
File.open("filename.txt", "w") do |file|
  file.puts "Hello, World!"
end
```

### File Appending
```ruby
File.open("filename.txt", "a") do |file|
  file.puts "New line"
end
```

## Error Handling

### Begin-Rescue
```ruby
begin
  # code that might raise an error
rescue => error
  # handle the error
ensure
  # always executed
end
```

### Raise Exceptions
```ruby
raise "This is an error message"
raise ArgumentError, "Invalid argument"
```

## Object-Oriented Programming

### Class Definition
```ruby
class MyClass
  def initialize(parameter)
    @instance_variable = parameter
  end
  
  def instance_method
    @instance_variable
  end
  
  def self.class_method
    # class method
  end
end
```

### Object Creation
```ruby
object = MyClass.new("parameter")
result = object.instance_method
```

### Inheritance
```ruby
class ChildClass < ParentClass
  def initialize
    super  # Call parent constructor
  end
end
```

## Common Patterns

### Input Validation
```ruby
loop do
  print "Enter a positive number: "
  input = gets.chomp.to_i
  break if input > 0
  puts "Invalid input. Please try again."
end
```

### Array Iteration
```ruby
# Each iterator
array.each do |item|
  puts item
end

# Each with index
array.each_with_index do |item, index|
  puts "#{index}: #{item}"
end

# Map (transform)
new_array = array.map { |item| item * 2 }

# Select (filter)
filtered = array.select { |item| item > 5 }

# Reject (filter out)
filtered = array.reject { |item| item <= 5 }
```

### Hash Iteration
```ruby
hash.each do |key, value|
  puts "#{key}: #{value}"
end

hash.each_key do |key|
  puts key
end

hash.each_value do |value|
  puts value
end
```

### Finding Maximum/Minimum
```ruby
max_value = array.max
min_value = array.min
max_value = array.max_by { |item| item.length }
```

### Menu System
```ruby
loop do
  puts "1. Option One"
  puts "2. Option Two"
  puts "3. Exit"
  print "Enter choice: "
  choice = gets.chomp.to_i
  
  case choice
  when 1
    # Handle option 1
  when 2
    # Handle option 2
  when 3
    break
  else
    puts "Invalid choice"
  end
end
```

## Functional Programming Features

### Blocks and Procs
```ruby
# Block
array.each { |item| puts item }

# Proc
my_proc = Proc.new { |x| x * 2 }
result = my_proc.call(5)

# Lambda
my_lambda = lambda { |x| x * 2 }
result = my_lambda.call(5)
```

### Method Chaining
```ruby
result = array
  .select { |x| x > 0 }
  .map { |x| x * 2 }
  .reduce(0, :+)
```

## Best Practices

1. **Use meaningful variable names** with underscores
2. **Add comments** to explain complex logic
3. **Validate all user inputs**
4. **Use appropriate data types**
5. **Handle errors gracefully**
6. **Keep methods focused and small**
7. **Use consistent indentation**
8. **Test with different inputs**

## Common Mistakes to Avoid

1. **Forgetting `end` statements** (if, def, class, etc.)
2. **Array index out of bounds** (Ruby arrays are 0-indexed)
3. **Infinite loops**
4. **Not initializing variables**
5. **String vs symbol confusion**
6. **Missing parentheses in expressions**
7. **Not closing files**

## Conversion from Lua

### Lua to Ruby
```lua
for i = 1, 10 do
    print(i)
end
```

Becomes:
```ruby
(1..10).each { |i| puts i }
```

### Variable Declaration
```lua
local numbers = {}
```

Becomes:
```ruby
numbers = []
```

### Function Definition
```lua
function add(a, b)
    return a + b
end
```

Becomes:
```ruby
def add(a, b)
  a + b
end
```

---

© 2025 Chuck Finch - Fragillidae Software 