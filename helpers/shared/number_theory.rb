require_relative 'primes'

def factorial(n)
  # Calculates the factorial of a number
  #
  # Args:
  #   n: Number to find the factorial of
  #
  # Returns:
  #   factorial of n
  
  f = 1
  n.times do |i|
    f *= (i+1)
  end
  f
end

def greatest_prime_factor(n)
  # Find the greatest prime factor of a number.
  #
  # Args:
  #   n: Number to find greatest prime factor of
  #
  # Returns:
  #   The greatest prime factor of n
  
  largest = 1
  (2..Math.sqrt(n).to_i).each do |i|
    if n % i == 0 && prime?(i)
      largest = i
    end
  end
  largest
end

def all_factors(n)
  # Returns all factors of a number n.
  #
  # Args:
  #   n: Number to find factors for
  #
  # Returns:
  #   Array of all factors of n
  
  factors = []
  (1..n).each do |i|
    if n % i == 0
      factors << i
    end
  end
  factors
end

def proper_factors(n)
  # Returns all proper factors of a number n (excluding 1 and n).
  #
  # Args:
  #   n: Number to find proper factors for
  #
  # Returns:
  #   Array of proper factors of n
  
  factors = []
  (2...n).each do |i|
    if n % i == 0
      factors << i
    end
  end
  factors
end

def proper_divisors(n)
  # Returns all proper divisors of a number n (excluding n itself).
  #
  # Args:
  #   n: Number to find proper divisors for
  #
  # Returns:
  #   Array of proper divisors of n
  
  factors = []
  (1...n).each do |i|
    if n % i == 0
      factors << i
    end
  end
  factors
end

def perfect?(n)
  # Checks if a number is perfect (sum of proper divisors equals the number).
  #
  # Args:
  #   n: Number to check
  #
  # Returns:
  #   true if n is perfect, false otherwise
  
  tmp = proper_divisors(n)
  total = tmp.sum
  total == n
end

def abundant?(n)
  # Checks if a number is abundant (sum of proper divisors exceeds the number).
  #
  # Args:
  #   n: Number to check
  #
  # Returns:
  #   true if n is abundant, false otherwise
  
  tmp = proper_divisors(n)
  total = tmp.sum
  total > n
end

def deficient?(n)
  # Checks if a number is deficient (sum of proper divisors is less than the number).
  #
  # Args:
  #   n: Number to check
  #
  # Returns:
  #   true if n is deficient, false otherwise
  
  tmp = proper_divisors(n)
  total = tmp.sum
  total < n
end

def triangular?(n)
  # Checks if a number is triangular.
  #
  # Args:
  #   n: Number to check
  #
  # Returns:
  #   true if n is triangular, false otherwise
  
  ((-1 + Math.sqrt(1 + (8 * n))) / 2) % 1 == 0
end

def pentagonal?(n)
  # Checks if a number is pentagonal.
  #
  # Args:
  #   n: Number to check
  #
  # Returns:
  #   true if n is pentagonal, false otherwise
  
  (1 + Math.sqrt(24 * n + 1)) % 6 == 0
end

def hexagonal?(n)
  # Checks if a number is hexagonal.
  #
  # Args:
  #   n: Number to check
  #
  # Returns:
  #   true if n is hexagonal, false otherwise
  
  (1 + Math.sqrt(8 * n + 1)) % 4 == 0
end

def pandigital?(n, b, z)
  # Checks if a number is pandigital
  #
  # Args:
  #   n: Number to check
  #   b: Base (if > 0) or auto (if 0)
  #   z: Whether to include 0 as a digit
  #
  # Returns:
  #   true if pandigital, false otherwise
  
  digits = n.to_s.chars.uniq
  
  # do we include zero as a digit
  a = z ? 0 : 1
  
  # do we use auto or fixed base
  base = b > 0 ? b : digits.length
  
  # final check each digit only occurs once in n
  (a..base).each do |i|
    digit_count = n.to_s.count(i.to_s)
    return false if digit_count < 1 || digit_count > 1
  end
  
  true
end

def curious?(n)
  # Checks if a number is equal to the sum of the factorials of its digits
  #
  # Args:
  #   n: Number to check
  #
  # Returns:
  #   true if n is curious, false otherwise
  
  n.to_s.chars.map { |digit| factorial(digit.to_i) }.sum == n
end

def circular?(n)
  # Checks if all numbers created by permutating a numbers digits, are prime
  #
  # Args:
  #   n: Number to check
  #
  # Returns:
  #   true if n is circular, false otherwise
  
  l = n.to_s.length
  rotated_string = n.to_s
  
  l.times do
    first_letter = rotated_string[0]
    remaining_chars = rotated_string[1..-1]
    rotated_string = remaining_chars + first_letter
    return false unless prime?(rotated_string.to_i)
  end
  
  true
end 