def hamming_weight(x)
  # Returns the number of 1's in the binary representation of a non-negative integer.
  #
  # Args:
  #   x: Non-negative integer
  #
  # Returns:
  #   Number of 1's in the binary representation of x
  
  x.to_s(2).count('1')
end 