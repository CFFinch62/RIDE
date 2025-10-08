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

def left_truncatable_prime?(n)
  # Check if a number is a left truncatable prime.
  #
  # Args:
  #   n: Number to check
  #
  # Returns:
  #   true if n is left truncatable, false otherwise
  
  str_num = n.to_s
  cnt = 1
  
  return false if str_num.include?('0')
  
  (str_num.length - 1).times do
    str_num = str_num[1..-1]
    int_num = str_num.to_i
    if prime?(int_num)
      cnt += 1
    end
  end

  cnt == n.to_s.length
end

def right_truncatable_prime?(n)
  # Check if a number is a right truncatable prime.
  #
  # Args:
  #   n: Number to check
  #
  # Returns:
  #   true if n is right truncatable, false otherwise
  
  str_num = n.to_s
  cnt = 1
  
  return false if str_num.include?('0')
  
  (str_num.length - 1).times do
    str_num = str_num[0...-1]
    int_num = str_num.to_i
    if prime?(int_num)
      cnt += 1
    end
  end
  
  cnt == n.to_s.length
end

def get_primes_up_to(n)
  # Returns an array of all primes up to n using Sieve of Eratosthenes.
  #
  # Args:
  #   n: Upper limit
  #
  # Returns:
  #   Array of primes up to n
  
  sieve = Array.new(n + 1, true)
  sieve[0] = sieve[1] = false
  
  (2..Math.sqrt(n).to_i).each do |i|
    if sieve[i]
      (i*i).step(n, i) do |j|
        sieve[j] = false
      end
    end
  end
  
  sieve.each_with_index.select { |is_prime, _| is_prime }.map { |_, i| i }
end 