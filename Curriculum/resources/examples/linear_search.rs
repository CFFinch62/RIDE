// ============================================================================
// LINEAR SEARCH
// ============================================================================
// This program demonstrates searching algorithms
// Shows: Linear search, vector operations, algorithm analysis
// ============================================================================

use std::io::{self, Write};

fn main() {
    println!("=== Linear Search Algorithm ===");
    println!("This program demonstrates linear search on a vector of numbers");
    println!();

    // Initialize a vector with some numbers
    let numbers = vec![23, 45, 12, 67, 89, 34, 56, 78, 90, 123, 45, 67, 89, 12, 34];
    
    println!("Vector: {:?}", numbers);
    println!("Vector length: {}", numbers.len());
    println!();

    // Demonstrate linear search
    loop {
        print!("Enter a number to search for (or 'q' to quit): ");
        io::stdout().flush().unwrap();
        
        let mut input = String::new();
        io::stdin().read_line(&mut input).unwrap();
        let input = input.trim();

        if input.to_lowercase() == "q" {
            break;
        }

        let search_value: i32 = match input.parse() {
            Ok(num) => num,
            Err(_) => {
                println!("Invalid input! Please enter a number or 'q' to quit.");
                println!();
                continue;
            }
        };

        // Perform linear search
        let result = linear_search(&numbers, search_value);
        
        match result {
            Some(position) => {
                println!("✓ Found {} at position {} (index {})", search_value, position + 1, position);
                println!("  Value at position: {}", numbers[position]);
            }
            None => {
                println!("✗ {} not found in the vector", search_value);
            }
        }

        // Show all occurrences
        let all_positions = linear_search_all(&numbers, search_value);
        if all_positions.len() > 1 {
            println!("  All occurrences at positions: {:?}", all_positions.iter().map(|&x| x + 1).collect::<Vec<_>>());
        }

        println!();
    }

    // Demonstrate search statistics
    println!("=== Search Statistics ===");
    
    let unique_values: std::collections::HashSet<_> = numbers.iter().collect();
    println!("Unique values in vector: {}", unique_values.len());
    
    let duplicates = numbers.len() - unique_values.len();
    println!("Duplicate values: {}", duplicates);

    // Find most common value
    let mut frequency = std::collections::HashMap::new();
    for &num in &numbers {
        *frequency.entry(num).or_insert(0) += 1;
    }
    
    let most_common = frequency.iter().max_by_key(|&(_, count)| count).unwrap();
    println!("Most common value: {} (appears {} times)", most_common.0, most_common.1);

    // Demonstrate search performance
    println!();
    println!("=== Performance Analysis ===");
    
    let test_values = vec![23, 90, 999, 45, 12];
    
    for &test_value in &test_values {
        let start = std::time::Instant::now();
        let result = linear_search(&numbers, test_value);
        let duration = start.elapsed();
        
        match result {
            Some(pos) => {
                println!("Search for {}: Found at position {} in {:?}", test_value, pos + 1, duration);
            }
            None => {
                println!("Search for {}: Not found in {:?}", test_value, duration);
            }
        }
    }

    println!();
    println!("Linear search demonstration complete!");
}

fn linear_search(numbers: &[i32], target: i32) -> Option<usize> {
    for (index, &value) in numbers.iter().enumerate() {
        if value == target {
            return Some(index);
        }
    }
    None
}

fn linear_search_all(numbers: &[i32], target: i32) -> Vec<usize> {
    let mut positions = Vec::new();
    
    for (index, &value) in numbers.iter().enumerate() {
        if value == target {
            positions.push(index);
        }
    }
    
    positions
}

// ============================================================================
// EXPECTED OUTPUT:
// === Linear Search Algorithm ===
// This program demonstrates linear search on a vector of numbers
//
// Vector: [23, 45, 12, 67, 89, 34, 56, 78, 90, 123, 45, 67, 89, 12, 34]
// Vector length: 15
//
// Enter a number to search for (or 'q' to quit): 45
// ✓ Found 45 at position 2 (index 1)
//   Value at position: 45
//   All occurrences at positions: [2, 11]
//
// Enter a number to search for (or 'q' to quit): 999
// ✗ 999 not found in the vector
//
// Enter a number to search for (or 'q' to quit): q
//
// === Search Statistics ===
// Unique values in vector: 10
// Duplicate values: 5
// Most common value: 45 (appears 2 times)
//
// === Performance Analysis ===
// Search for 23: Found at position 1 in 123ns
// Search for 90: Found at position 9 in 89ns
// Search for 999: Not found in 156ns
// Search for 45: Found at position 2 in 67ns
// Search for 12: Found at position 3 in 78ns
//
// Linear search demonstration complete!
// ============================================================================ 