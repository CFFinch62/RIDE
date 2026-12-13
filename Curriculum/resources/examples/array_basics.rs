// ============================================================================
// ARRAY BASICS
// ============================================================================
// This program demonstrates basic vector operations
// Shows: Vector declaration, initialization, access, modification, ownership
// ============================================================================

use std::io::{self, Write};

fn main() {
    println!("=== Array Basics Demonstration ===");

    // Initialize vectors (arrays in Rust)
    let mut numbers: Vec<i32> = Vec::new();
    let mut names: Vec<String> = Vec::new();
    let mut scores: Vec<f64> = Vec::new();

    // Initialize number vector
    println!();
    println!("1. Number Vector Operations:");
    for i in 1..=10 {
        numbers.push(i * 2);
    }

    print!("Vector initialized with even numbers: ");
    for num in &numbers {
        print!("{} ", num);
    }
    println!();

    // Modify specific elements
    numbers[2] = 99; // Index 2 is the third element
    numbers[6] += 10;
    print!("After modifications: ");
    for num in &numbers {
        print!("{} ", num);
    }
    println!();

    // Initialize string vector
    println!();
    println!("2. String Vector Operations:");
    names.push("Alice".to_string());
    names.push("Bob".to_string());
    names.push("Charlie".to_string());
    names.push("Diana".to_string());
    names.push("Eve".to_string());

    println!("Names vector:");
    for (i, name) in names.iter().enumerate() {
        println!("Position {}: {}", i + 1, name);
    }

    // String concatenation
    println!("First and last names combined: {} and {}", names[0], names[4]);

    // Initialize real number vector
    println!();
    println!("3. Real Number Vector Operations:");
    for i in 1..=8 {
        scores.push(60.0 + (i as f64 * 5.0)); // Simulate random scores 60-100
    }

    println!("Scores:");
    for (i, score) in scores.iter().enumerate() {
        println!("Student {}: {:.1}", i + 1, score);
    }

    // Vector statistics
    let sum: f64 = scores.iter().sum();
    let max = scores.iter().fold(f64::NEG_INFINITY, |a, &b| a.max(b));
    let min = scores.iter().fold(f64::INFINITY, |a, &b| a.min(b));
    let average = sum / scores.len() as f64;

    println!();
    println!("Score Statistics:");
    println!("Average: {:.2}", average);
    println!("Highest: {:.1}", max);
    println!("Lowest: {:.1}", min);
    println!("Range: {:.1}", max - min);

    // Vector copying
    println!();
    println!("4. Vector Copying:");
    let copy = numbers.clone();

    print!("Copying numbers vector to copy vector: ");
    for num in &numbers {
        print!("{} ", num);
    }
    println!();

    print!("Copied vector: ");
    for num in &copy {
        print!("{} ", num);
    }
    println!();

    // Vector reversal
    println!();
    println!("5. Vector Reversal:");
    let reversed: Vec<i32> = numbers.iter().rev().cloned().collect();

    print!("Original vector: ");
    for num in &numbers {
        print!("{} ", num);
    }
    println!();

    print!("Reversed vector: ");
    for num in &reversed {
        print!("{} ", num);
    }
    println!();

    // Vector searching
    println!();
    println!("6. Vector Searching:");
    let search_value = 99;
    let found_position = numbers.iter().position(|&x| x == search_value);

    match found_position {
        Some(pos) => println!("Value {} found at position {}", search_value, pos + 1),
        None => println!("Value {} not found in vector", search_value),
    }

    // Vector operations with iterators
    println!();
    println!("7. Iterator Operations:");
    
    // Filter even numbers
    let even_numbers: Vec<i32> = numbers.iter().filter(|&&x| x % 2 == 0).cloned().collect();
    print!("Even numbers: ");
    for num in &even_numbers {
        print!("{} ", num);
    }
    println!();

    // Map to double values
    let doubled: Vec<i32> = numbers.iter().map(|&x| x * 2).collect();
    print!("Doubled values: ");
    for num in &doubled {
        print!("{} ", num);
    }
    println!();

    // Count elements
    println!("Total elements in numbers vector: {}", numbers.len());
    println!("Even numbers count: {}", even_numbers.len());

    println!("Array basics demonstration complete!");
}

// ============================================================================
// EXPECTED OUTPUT:
// === Array Basics Demonstration ===
//
// 1. Number Vector Operations:
// Vector initialized with even numbers: 2 4 6 8 10 12 14 16 18 20
// After modifications: 2 4 99 8 10 12 24 16 18 20
//
// 2. String Vector Operations:
// Names vector:
// Position 1: Alice
// Position 2: Bob
// Position 3: Charlie
// Position 4: Diana
// Position 5: Eve
// First and last names combined: Alice and Eve
//
// 3. Real Number Vector Operations:
// Scores:
// Student 1: 65.0
// Student 2: 70.0
// Student 3: 75.0
// Student 4: 80.0
// Student 5: 85.0
// Student 6: 90.0
// Student 7: 95.0
// Student 8: 100.0
//
// Score Statistics:
// Average: 82.50
// Highest: 100.0
// Lowest: 65.0
// Range: 35.0
//
// 4. Vector Copying:
// Copying numbers vector to copy vector: 2 4 99 8 10 12 24 16 18 20
// Copied vector: 2 4 99 8 10 12 24 16 18 20
//
// 5. Vector Reversal:
// Original vector: 2 4 99 8 10 12 24 16 18 20
// Reversed vector: 20 18 16 24 12 10 8 99 4 2
//
// 6. Vector Searching:
// Value 99 found at position 3
//
// 7. Iterator Operations:
// Even numbers: 2 4 8 10 12 24 16 18 20
// Doubled values: 4 8 198 16 20 24 48 32 36 40
// Total elements in numbers vector: 10
// Even numbers count: 9
// Array basics demonstration complete!
// ============================================================================ 