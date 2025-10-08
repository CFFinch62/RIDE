require 'securerandom'

def dec_to_bin(n)
  # Converts a decimal number to binary.
  #
  # Args:
  #   n: Decimal number to convert
  #
  # Returns:
  #   Binary string representation
  
  n.to_s(2)
end

def rnd_bin_str(n)
  # Generates a random binary string of length n.
  #
  # Args:
  #   n: Length of the binary string
  #
  # Returns:
  #   Random binary string
  
  bin_str = ""
  n.times do
    bin_str += rand(2).to_s
  end
  bin_str
end

def sum_digits(n)
  # Calculates the sum of digits in a number.
  #
  # Args:
  #   n: Number to sum digits of
  #
  # Returns:
  #   Sum of digits
  
  n.to_s.chars.map(&:to_i).sum
end 