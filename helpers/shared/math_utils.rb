def choose(r, d)
  # Calculates the binomial coefficient (r choose d).
  #
  # Args:
  #   r: Total number of items
  #   d: Number of items to choose
  #
  # Returns:
  #   Binomial coefficient
  
  (factorial(r) / (factorial(d) * factorial(r-d))).to_i
end

def factorial(n)
  # Helper method to calculate factorial
  return 1 if n <= 1
  (1..n).inject(:*)
end

def create_integer_set(start, limit)
  # Creates a set containing integers from start up to the given limit (inclusive).
  #
  # Args:
  #   start: Starting integer
  #   limit: An integer specifying the upper bound of the set.
  #
  # Returns:
  #   A set containing integers from start to limit.
  
  if !limit.is_a?(Integer) || limit < 1
    raise ArgumentError, "Limit must be a positive integer."
  end
  if !start.is_a?(Integer) || start < 1
    raise ArgumentError, "Start must be a positive integer."
  end
  
  (start..limit).to_set
end

def find_abundant_numbers(limit)
  # Finds abundant numbers up to the given limit
  #
  # Args:
  #   limit: Upper bound for finding abundant numbers
  #
  # Returns:
  #   Array of abundant numbers up to limit
  
  sum_of_divisors = Array.new(limit + 1, 0)  # Initialize an array to store sum of divisors

  (2..limit).each do |i|  # Iterate through numbers starting from 2
    (i * 2..limit).step(i) do |j|  # Iterate through multiples
      sum_of_divisors[j] += i  # Add the divisor to the sum of divisors
    end
  end

  abundant_numbers = []
  (2..limit).each do |i|  # Check for abundance
    if sum_of_divisors[i] > i
      abundant_numbers << i
    end
  end

  abundant_numbers
end

def pairwise_sums(numbers)
  # Generates all possible sums of combinations of 2 numbers from a list.
  # This is an efficient implementation that avoids duplicate calculations.
  #
  # Args:
  #   numbers: Array of numbers to generate pairwise sums from
  #
  # Returns:
  #   Array of all possible sums of combinations of 2 numbers
  
  sums = []
  n = numbers.length
  (0...n).each do |i|
    ((i + 1)...n).each do |j|
      sums << numbers[i] + numbers[j]
    end
  end
  sums
end

def unique_pairwise_sums(numbers, limit)
  # Generates all possible unique sums of combinations of 2 numbers from a list.
  # This is an efficient implementation that avoids duplicate calculations.
  #
  # Args:
  #   numbers: Array of numbers to generate pairwise sums from
  #   limit: Upper bound for the sums
  #
  # Returns:
  #   Set of all unique sums of combinations of 2 numbers up to limit
  
  sums = Set.new
  numbers.each do |num1|
    numbers.each do |num2|
      if num1 + num2 < limit
        sums.add(num1 + num2)
      end
    end
  end
  sums
end

def square?(x)
  # Checks if a number is a perfect square.
  #
  # Args:
  #   x: Number to check
  #
  # Returns:
  #   true if x is a perfect square, false otherwise
  
  return false if x < 0
  y = Math.sqrt(x).to_i
  y * y == x
end

def odd?(n)
  # Checks if a number is odd.
  #
  # Args:
  #   n: Number to check
  #
  # Returns:
  #   true if n is odd, false otherwise
  
  n % 2 != 0
end

def progress_bar(progress, total)
  # Displays a progress bar.
  #
  # Args:
  #   progress: Current progress
  #   total: Total amount
  #
  # Returns:
  #   None (prints progress bar)
  
  percent = 100 * (progress.to_f / total)
  bar = 'X' * percent.to_i + '-' * (100 - percent.to_i)
  print "\r|#{bar}| #{percent.round(2)}%"
end 