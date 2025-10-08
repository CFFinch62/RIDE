def prime?(n)
  # Check if a number is prime.
  #
  # Args:
  #   n: Number to check
  #
  # Returns:
  #   true if n is prime, false otherwise
  
  return false if n < 2
  (2..Math.sqrt(n).to_i).each do |i|
    return false if n % i == 0
  end
  true
end 