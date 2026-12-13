// ============================================================================
// DATA PROCESSING
// ============================================================================
// This program demonstrates while loops and data validation
// Shows: While loops, data validation, vector operations, error handling
// ============================================================================

use std::io::{self, Write};

fn main() {
    println!("=== Data Processing ===");
    println!("Enter numbers to process (enter -999 to finish):");
    println!();

    let mut numbers: Vec<i32> = Vec::new();
    let mut count = 0;
    let mut total = 0;

    loop {
        count += 1;
        print!("Enter number {}: ", count);
        io::stdout().flush().unwrap();
        
        let mut input = String::new();
        io::stdin().read_line(&mut input).unwrap();
        
        let number: i32 = match input.trim().parse() {
            Ok(num) => num,
            Err(_) => {
                println!("Invalid input! Please enter a valid number.");
                count -= 1; // Don't count invalid inputs
                continue;
            }
        };

        if number == -999 {
            break;
        }

        numbers.push(number);
        total += number;

        // Display running statistics
        let average = total as f64 / numbers.len() as f64;
        println!("Running total: {}, Count: {}, Average: {:.2}", total, numbers.len(), average);
    }

    if numbers.is_empty() {
        println!("No valid numbers entered.");
        return;
    }

    // Calculate final statistics
    let final_average = total as f64 / numbers.len() as f64;
    let max = *numbers.iter().max().unwrap();
    let min = *numbers.iter().min().unwrap();
    let range = max - min;

    // Count positive, negative, and zero values
    let positive_count = numbers.iter().filter(|&&x| x > 0).count();
    let negative_count = numbers.iter().filter(|&&x| x < 0).count();
    let zero_count = numbers.iter().filter(|&&x| x == 0).count();

    // Find even and odd numbers
    let even_count = numbers.iter().filter(|&&x| x % 2 == 0).count();
    let odd_count = numbers.len() - even_count;

    // Display results
    println!();
    println!("=== Processing Results ===");
    println!("Numbers entered: {:?}", numbers);
    println!("Total count: {}", numbers.len());
    println!("Sum: {}", total);
    println!("Average: {:.2}", final_average);
    println!("Maximum: {}", max);
    println!("Minimum: {}", min);
    println!("Range: {}", range);

    println!();
    println!("=== Number Analysis ===");
    println!("Positive numbers: {}", positive_count);
    println!("Negative numbers: {}", negative_count);
    println!("Zero values: {}", zero_count);
    println!("Even numbers: {}", even_count);
    println!("Odd numbers: {}", odd_count);

    // Display sorted list
    println!();
    println!("=== Sorted Numbers ===");
    let mut sorted = numbers.clone();
    sorted.sort();
    println!("Ascending: {:?}", sorted);
    
    sorted.sort_by(|a, b| b.cmp(a));
    println!("Descending: {:?}", sorted);

    // Find duplicates
    println!();
    println!("=== Duplicate Analysis ===");
    let mut seen = std::collections::HashSet::new();
    let mut duplicates = std::collections::HashSet::new();
    
    for &num in &numbers {
        if !seen.insert(num) {
            duplicates.insert(num);
        }
    }
    
    if duplicates.is_empty() {
        println!("No duplicate numbers found.");
    } else {
        println!("Duplicate numbers: {:?}", duplicates);
    }

    println!();
    println!("Data processing complete!");
}

// ============================================================================
// EXPECTED OUTPUT:
// === Data Processing ===
// Enter numbers to process (enter -999 to finish):
//
// Enter number 1: 15
// Running total: 15, Count: 1, Average: 15.00
// Enter number 2: -7
// Running total: 8, Count: 2, Average: 4.00
// Enter number 3: 0
// Running total: 8, Count: 3, Average: 2.67
// Enter number 4: 42
// Running total: 50, Count: 4, Average: 12.50
// Enter number 5: -999
//
// === Processing Results ===
// Numbers entered: [15, -7, 0, 42]
// Total count: 4
// Sum: 50
// Average: 12.50
// Maximum: 42
// Minimum: -7
// Range: 49
//
// === Number Analysis ===
// Positive numbers: 2
// Negative numbers: 1
// Zero values: 1
// Even numbers: 2
// Odd numbers: 2
//
// === Sorted Numbers ===
// Ascending: [-7, 0, 15, 42]
// Descending: [42, 15, 0, -7]
//
// === Duplicate Analysis ===
// No duplicate numbers found.
//
// Data processing complete!
// ============================================================================ 