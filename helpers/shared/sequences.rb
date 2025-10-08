def collatz_chain(n)
  # Generates the Collatz chain for a number n.
  #
  # Args:
  #   n: Starting number
  #
  # Returns:
  #   Array of numbers in the Collatz chain
  
  chain = [n]
  
  if n.even?
    tmp = n / 2
    chain << tmp
    while tmp != 1
      if tmp.even?
        tmp /= 2
        chain << tmp
      else
        tmp = (3 * tmp) + 1
        chain << tmp
      end
    end
  else
    tmp = (3 * n) + 1
    chain << tmp
    while tmp != 1
      if tmp.even?
        tmp /= 2
        chain << tmp
      else
        tmp = (3 * tmp) + 1
        chain << tmp
      end
    end
  end
  
  chain
end

def lychrel?(n)
  # Checks if a number is a Lychrel number.
  #
  # Args:
  #   n: Number to check
  #
  # Returns:
  #   true if n is a Lychrel number, false otherwise
  
  rn = n.to_s.reverse.to_i
  nn = n
  i = 0
  while i < 51
    nn = nn + rn
    if palindrome?(nn.to_s)
      return false
    end
    i += 1
    rn = nn.to_s.reverse.to_i
  end
  true
end

def curzon?(num)
  # Checks if a number is a Curzon number.
  #
  # Args:
  #   num: Number to check
  #
  # Returns:
  #   true if num is a Curzon number, false otherwise
  
  elv = 2 ** num + 1
  mul = 2 * num + 1
  res = elv % mul
  res == 0
end

def palindrome?(s)
  # Helper method: Checks if a string is a palindrome
  s == s.reverse
end 