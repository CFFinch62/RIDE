import json
import os
from pathlib import Path

class TemplatesManager:
    def __init__(self):
        self.templates_dir = Path("templates")
        self.templates_dir.mkdir(exist_ok=True)
        self.templates_file = self.templates_dir / "templates.json"
        self.user_templates_file = self.templates_dir / "user_templates.json"
        self.initialize_default_templates()
        self.initialize_user_templates()

    def initialize_default_templates(self):
        """Initialize default templates if they don't exist."""
        if not self.templates_file.exists():
            default_templates = {
                "basic_structure": {
                    "name": "Basic Ruby Program",
                    "description": "Basic template for a Ruby program",
                    "code": '''#!/usr/bin/env ruby
# Basic Ruby Program

# Main method
def main
  # Your code here
  puts "Hello, World!"
end

# Call main if this file is executed directly
main if __FILE__ == $PROGRAM_NAME
'''
                },
                "prime_numbers": {
                    "name": "Prime Number Generator",
                    "description": "Efficient prime number generator using Sieve of Eratosthenes",
                    "code": '''# Generate all prime numbers up to limit using Sieve of Eratosthenes
# Returns an array of primes
def generate_primes(limit)
  sieve = Array.new(limit + 1, true)
  sieve[0] = sieve[1] = false
  
  (2..Math.sqrt(limit).to_i).each do |i|
    if sieve[i]
      (i*i..limit).step(i) do |j|
        sieve[j] = false
      end
    end
  end
  
  sieve.each_with_index.select { |is_prime, _| is_prime }.map { |_, i| i }
end
'''
                },
                "fibonacci": {
                    "name": "Fibonacci Sequence",
                    "description": "Efficient Fibonacci number generator",
                    "code": '''# Generate the nth Fibonacci number using dynamic programming
def fibonacci(n)
  return n if n <= 1
  
  a, b = 0, 1
  (2..n).each do |_|
    a, b = b, a + b
  end
  
  b
end
'''
                },
                "gcd_lcm": {
                    "name": "GCD and LCM",
                    "description": "Greatest Common Divisor and Least Common Multiple",
                    "code": '''# Calculate Greatest Common Divisor using Euclidean algorithm
def gcd(a, b)
  while b != 0
    a, b = b, a % b
  end
  a
end

# Calculate Least Common Multiple using GCD
def lcm(a, b)
  (a * b) / gcd(a, b)
end
'''
                },
                "pandigital": {
                    "name": "Pandigital Number Checker",
                    "description": "Check if a number is pandigital (contains all digits 1-9 exactly once)",
                    "code": '''# Check if a number is pandigital (contains all digits from start to end exactly once)
def pandigital?(n, start=1, end_digit=9)
  s = n.to_s
  s.length == end_digit - start + 1 && 
    s.chars.map(&:to_i).sort == (start..end_digit).to_a
end
'''
                },
                "palindrome": {
                    "name": "Palindrome Checker",
                    "description": "Check if a number or string is a palindrome",
                    "code": '''# Check if a number or string is a palindrome
def palindrome?(n)
  s = n.to_s
  s == s.reverse
end
'''
                },
                "digit_sum": {
                    "name": "Digit Sum Calculator",
                    "description": "Calculate the sum of digits in a number",
                    "code": '''# Calculate the sum of digits in a number
def digit_sum(n)
  n.to_s.chars.map(&:to_i).sum
end
'''
                },
                "factorial": {
                    "name": "Factorial Calculator",
                    "description": "Calculate factorial of a number",
                    "code": '''# Calculate factorial of a number using iterative approach
def factorial(n)
  result = 1
  (2..n).each do |i|
    result *= i
  end
  result
end
'''
                },
                "divisors": {
                    "name": "Divisors Calculator",
                    "description": "Find all divisors of a number",
                    "code": '''# Find all divisors of a number
# Returns a sorted array of divisors
def get_divisors(n)
  divisors = []
  (1..Math.sqrt(n).to_i).each do |i|
    if n % i == 0
      divisors << i
      divisors << n / i unless i == n / i
    end
  end
  divisors.sort
end
'''
                },
                "prime_factors": {
                    "name": "Prime Factorization",
                    "description": "Find prime factors of a number",
                    "code": '''# Find prime factors of a number
# Returns a hash of prime factors and their exponents
def prime_factors(n)
  factors = Hash.new(0)
  
  # Handle 2 separately
  while n % 2 == 0
    factors[2] += 1
    n /= 2
  end
  
  # Check odd numbers up to sqrt(n)
  i = 3
  while i * i <= n
    while n % i == 0
      factors[i] += 1
      n /= i
    end
    i += 2
  end
  
  # If n is a prime > 2
  factors[n] = 1 if n > 2
  
  factors
end
'''
                },
                "class_template": {
                    "name": "Ruby Class Template",
                    "description": "Template for a Ruby class with initialization",
                    "code": '''# A template for a Ruby class
class MyClass
  attr_accessor :property1, :property2
  
  def initialize(property1, property2 = nil)
    @property1 = property1
    @property2 = property2
  end
  
  def my_method
    # Method implementation
    puts "Called my_method with #{@property1} and #{@property2}"
  end
  
  private
  
  def private_helper
    # Private helper method
  end
end
'''
                },
                "file_io": {
                    "name": "File I/O Operations",
                    "description": "Common file reading and writing operations in Ruby",
                    "code": '''# Read a file line by line
def read_file(filename)
  content = []
  File.open(filename, 'r') do |file|
    file.each_line do |line|
      content << line.chomp
    end
  end
  content
end

# Write data to a file
def write_file(filename, data)
  File.open(filename, 'w') do |file|
    if data.is_a?(Array)
      data.each { |line| file.puts(line) }
    else
      file.write(data)
    end
  end
end
'''
                }
            }
            self.save_templates(default_templates)

    def initialize_user_templates(self):
        """Initialize user templates file if it doesn't exist."""
        if not self.user_templates_file.exists():
            self.save_user_templates({})

    def save_templates(self, templates):
        """Save default templates to JSON file."""
        with open(self.templates_file, 'w') as f:
            json.dump(templates, f, indent=4)

    def save_user_templates(self, templates):
        """Save user templates to JSON file."""
        with open(self.user_templates_file, 'w') as f:
            json.dump(templates, f, indent=4)

    def load_templates(self):
        """Load all templates (both default and user)."""
        templates = {}
        
        # Load default templates
        if self.templates_file.exists():
            with open(self.templates_file, 'r') as f:
                templates.update(json.load(f))
        
        # Load user templates
        if self.user_templates_file.exists():
            with open(self.user_templates_file, 'r') as f:
                user_templates = json.load(f)
                # Prefix user template keys to avoid conflicts
                for key, value in user_templates.items():
                    templates[f"user_{key}"] = value
        
        return templates

    def get_template(self, template_name):
        """Get a specific template by name."""
        templates = self.load_templates()
        return templates.get(template_name)

    def add_user_template(self, name, template_data):
        """Add a new user template."""
        # Load existing user templates
        user_templates = {}
        if self.user_templates_file.exists():
            with open(self.user_templates_file, 'r') as f:
                user_templates = json.load(f)
        
        # Add new template
        user_templates[name] = template_data
        self.save_user_templates(user_templates)

    def delete_user_template(self, template_name):
        """Delete a user template."""
        if not template_name.startswith("user_"):
            return False
            
        # Load existing user templates
        user_templates = {}
        if self.user_templates_file.exists():
            with open(self.user_templates_file, 'r') as f:
                user_templates = json.load(f)
        
        # Remove the template
        base_name = template_name[5:]  # Remove "user_" prefix
        if base_name in user_templates:
            del user_templates[base_name]
            self.save_user_templates(user_templates)
            return True
        return False 