def caesar_cipher_decoder(message, offset)
  # Decodes a message using the Caesar cipher.
  #
  # Args:
  #   message: Message to decode
  #   offset: Number of positions to shift
  #
  # Returns:
  #   Decoded message
  
  alphabet = "abcdefghijklmnopqrstuvwxyz"
  punctuation = [" ", ",", ".", "!", "?"]
  decoded_message = ""
  
  message.each_char do |char|
    if punctuation.include?(char)
      decoded_message += char
    else
      decoded_message += alphabet[(alphabet.index(char) + offset) % alphabet.length]
    end
  end
  
  decoded_message
end

def caesar_cipher_encoder(message, offset)
  # Encodes a message using the Caesar cipher.
  #
  # Args:
  #   message: Message to encode
  #   offset: Number of positions to shift
  #
  # Returns:
  #   Encoded message
  
  alphabet = "abcdefghijklmnopqrstuvwxyz"
  punctuation = [" ", ",", ".", "!", "?"]
  coded_message = ""
  
  message.each_char do |char|
    if punctuation.include?(char)
      coded_message += char
    else
      coded_message += alphabet[(alphabet.index(char) + offset) % alphabet.length]
    end
  end
  
  coded_message
end

def vigenere_cipher_decoder(message, key)
  # Decodes a message using the Vigenère cipher.
  #
  # Args:
  #   message: Message to decode
  #   key: Key to use for decoding
  #
  # Returns:
  #   Decoded message
  
  alphabet = "abcdefghijklmnopqrstuvwxyz"
  punctuation = [" ", ",", "'", ".", "!", "?"]
  decoded_message = ""
  ki = 0
  
  message.each_char.with_index do |char, i|
    if ki >= key.length
      ki = 0
    end
    
    if punctuation.include?(char)
      decoded_message += char
    else
      offset = alphabet.index(key[ki])
      location = (alphabet.index(char) - offset) % 26
      decoded_message += alphabet[location]
      ki += 1
    end
  end
  
  decoded_message
end

def vigenere_cipher_encoder(message, key)
  # Encodes a message using the Vigenère cipher.
  #
  # Args:
  #   message: Message to encode
  #   key: Key to use for encoding
  #
  # Returns:
  #   Encoded message
  
  alphabet = "abcdefghijklmnopqrstuvwxyz"
  punctuation = [" ", ",", "'", ".", "!", "?"]
  encoded_message = ""
  ki = 0
  
  message.each_char.with_index do |char, i|
    if ki >= key.length
      ki = 0
    end
    
    if punctuation.include?(char)
      encoded_message += char
    else
      offset = alphabet.index(key[ki])
      location = (alphabet.index(char) + offset) % 26
      encoded_message += alphabet[location]
      ki += 1
    end
  end
  
  encoded_message
end 