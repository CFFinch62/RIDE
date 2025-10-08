def bubble_sort(arr, d=true)
  # Sorts an array using bubble sort algorithm.
  #
  # Args:
  #   arr: Array to sort
  #   d: true for ascending order, false for descending
  #
  # Returns:
  #   Sorted array
  
  sorted = false
  until sorted
    sorted = true
    (0...arr.length-1).each do |i|
      if d
        if arr[i] > arr[i + 1]
          arr[i], arr[i + 1] = arr[i + 1], arr[i]
          sorted = false
        end
      else
        if arr[i] < arr[i + 1]
          arr[i], arr[i + 1] = arr[i + 1], arr[i]
          sorted = false
        end
      end
    end
  end
  arr
end

def get_2d_row(r, a)
  # Gets a specific row from a 2D array.
  #
  # Args:
  #   r: Row index
  #   a: 2D array
  #
  # Returns:
  #   The specified row
  
  a[r].clone
end

def get_2d_col(c, a)
  # Gets a specific column from a 2D array.
  #
  # Args:
  #   c: Column index
  #   a: 2D array
  #
  # Returns:
  #   The specified column
  
  a.map { |row| row[c] }
end 