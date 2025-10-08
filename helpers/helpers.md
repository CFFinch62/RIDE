# Ruby Helper Files

This document provides an overview of all helper files available in the RIDE helper system. These files contain utility functions that can be used across multiple Ruby projects.

## Helper Files Organization

Helper files in RIDE are organized in three locations:

1. **Built-in Shared Helpers** (`helpers/shared/`) - Pre-defined helper files that come with RIDE
2. **User Shared Helpers** (`helpers/user/`) - Your own reusable helpers that you want to share across projects
3. **Project-specific Helpers** (`projects/<project_name>/helpers/`) - Helpers specific to one project

## Import Guidelines

When using helper functions, it's important to import them correctly using Ruby's require system:

1. Use require_relative with the correct path:
   ```ruby
   # For project helper files
   require_relative 'helpers/number_theory'
   
   # For shared helpers in different projects
   require_relative '../../../helpers/shared/number_theory'
   ```

2. Call the functions directly:
   ```ruby
   # After requiring the file
   result = greatest_prime_factor(number)
   ```

## Number Theory Functions (`number_theory.rb`)

Functions for number theory operations and number classification:

- `greatest_prime_factor(n)`: Returns the greatest prime factor of a number n
- `all_factors(n)`: Returns all factors of a number n
- `proper_factors(n)`: Returns all proper factors of n (excluding n itself)
- `is_perfect?(n)`: Checks if a number is perfect (sum of proper divisors equals the number)
- `is_abundant?(n)`: Checks if a number is abundant (sum of proper divisors exceeds the number)
- `is_deficient?(n)`: Checks if a number is deficient (sum of proper divisors is less than the number)
- `is_triangular?(n)`: Checks if a number is triangular
- `is_pentagonal?(n)`: Checks if a number is pentagonal
- `is_hexagonal?(n)`: Checks if a number is hexagonal
- `is_pandigital?(n, base, zero_allowed)`: Checks if a number is pandigital in a given base

## String Utilities (`string_utils.rb`)

Functions for string manipulation and text processing:

- `palindrome?(s)`: Checks if a string is a palindrome
- `letter_to_num(ltr)`: Converts a letter to its position in the alphabet (A=1, B=2, etc.)
- `num_to_letter(num)`: Converts a number to its corresponding letter in the alphabet (1=A, 2=B, etc.)
- `word_score(word)`: Calculates the score of a word by summing the positions of its letters

## Cipher Functions (`ciphers.rb`)

Functions for encryption and decryption:

- `caesar_cipher_decode(message, offset)`: Decodes a message using the Caesar cipher
- `caesar_cipher_encode(message, offset)`: Encodes a message using the Caesar cipher
- `vigenere_cipher_decode(message, key)`: Decodes a message using the Vigenère cipher
- `vigenere_cipher_encode(message, key)`: Encodes a message using the Vigenère cipher

## Array Utilities (`array_utils.rb`)

Functions for array manipulation and sorting:

- `bubble_sort(arr, descending=true)`: Sorts an array using bubble sort algorithm
- `get_2d_row(row, array)`: Gets a specific row from a 2D array
- `get_2d_col(col, array)`: Gets a specific column from a 2D array

## Number Conversion (`number_conversion.rb`)

Functions for number conversion and binary operations:

- `decimal_to_binary(n)`: Converts a decimal number to binary
- `generate_random_binary_string(length)`: Generates a random binary string of length n
- `sum_digits(n)`: Calculates the sum of digits in a number

## Sequence Functions (`sequences.rb`)

Functions for generating and analyzing number sequences:

- `collatz_chain(n)`: Generates the Collatz chain for a number n
- `is_lychrel?(n)`: Checks if a number is a Lychrel number
- `is_curzon?(num)`: Checks if a number is a Curzon number

## Mathematical Utilities (`math_utils.rb`)

General mathematical utility functions:

- `choose(n, k)`: Calculates the binomial coefficient (n choose k)
- `create_integer_set(start, limit)`: Creates a set containing integers from start up to the given limit (inclusive)
- `find_abundant_numbers(limit)`: Finds all abundant numbers up to a given limit
- `pairwise_sums(numbers)`: Generates all possible sums of combinations of 2 numbers from a list
- `square?(x)`: Checks if a number is a perfect square
- `odd?(n)`: Checks if a number is odd
- `progress_bar(progress, total)`: Displays a progress bar

## Usage Example

To use these helper functions in your Ruby projects:

```ruby
# For project-specific helpers
require_relative 'helpers/primes'
require_relative 'helpers/string_utils'
require_relative 'helpers/math_utils'

# Example usage
if is_prime?(17)
  puts "17 is prime"
end

if palindrome?("racecar")
  puts "racecar is a palindrome"
end

if square?(16)
  puts "16 is a perfect square"
end
```

## Notes

- All functions include comments explaining their purpose, arguments, and return values
- Functions are organized by category for easy reference
- Some functions may have dependencies on others within their category
- Most functions are optimized for performance and readability 