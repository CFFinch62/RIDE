require_relative 'is_prime'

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