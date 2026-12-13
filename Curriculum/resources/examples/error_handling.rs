// ============================================================================
// ERROR HANDLING
// ============================================================================
// This program demonstrates robust error handling patterns
// Shows: Result types, Option types, error propagation, custom errors
// ============================================================================

use std::io::{self, Write};
use std::num::ParseIntError;
use std::fmt;

// Custom error types
#[derive(Debug)]
enum CalculatorError {
    DivisionByZero,
    InvalidInput(String),
    Overflow,
    ParseError(ParseIntError),
}

impl fmt::Display for CalculatorError {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        match self {
            CalculatorError::DivisionByZero => write!(f, "Division by zero is not allowed"),
            CalculatorError::InvalidInput(msg) => write!(f, "Invalid input: {}", msg),
            CalculatorError::Overflow => write!(f, "Arithmetic overflow occurred"),
            CalculatorError::ParseError(e) => write!(f, "Parse error: {}", e),
        }
    }
}

impl std::error::Error for CalculatorError {}

impl From<ParseIntError> for CalculatorError {
    fn from(err: ParseIntError) -> Self {
        CalculatorError::ParseError(err)
    }
}

fn main() {
    println!("=== Error Handling Demonstration ===");
    println!("This program demonstrates various error handling patterns in Rust");
    println!();

    // Demonstrate different error handling scenarios
    demonstrate_basic_error_handling();
    demonstrate_result_types();
    demonstrate_option_types();
    demonstrate_custom_errors();
    demonstrate_error_propagation();
    demonstrate_panic_handling();

    println!("Error handling demonstration complete!");
}

fn demonstrate_basic_error_handling() {
    println!("=== Basic Error Handling ===");
    
    // Safe division with error handling
    match safe_division(10, 2) {
        Ok(result) => println!("10 / 2 = {}", result),
        Err(e) => println!("Error: {}", e),
    }

    match safe_division(10, 0) {
        Ok(result) => println!("10 / 0 = {}", result),
        Err(e) => println!("Error: {}", e),
    }

    // Safe parsing with error handling
    match safe_parse_int("123") {
        Ok(num) => println!("Parsed '123' as: {}", num),
        Err(e) => println!("Parse error: {}", e),
    }

    match safe_parse_int("abc") {
        Ok(num) => println!("Parsed 'abc' as: {}", num),
        Err(e) => println!("Parse error: {}", e),
    }
}

fn demonstrate_result_types() {
    println!();
    println!("=== Result Types ===");
    
    let operations = vec![
        ("10 + 5", add_numbers(10, 5)),
        ("10 - 5", subtract_numbers(10, 5)),
        ("10 * 5", multiply_numbers(10, 5)),
        ("10 / 5", divide_numbers(10, 5)),
        ("10 / 0", divide_numbers(10, 0)),
        ("999999 * 999999", multiply_numbers(999999, 999999)),
    ];

    for (operation, result) in operations {
        match result {
            Ok(value) => println!("{} = {}", operation, value),
            Err(e) => println!("{} = Error: {}", operation, e),
        }
    }
}

fn demonstrate_option_types() {
    println!();
    println!("=== Option Types ===");
    
    let numbers = vec![Some(5), None, Some(10), None, Some(15)];
    
    for (i, num) in numbers.iter().enumerate() {
        match num {
            Some(value) => println!("Index {}: {}", i, value),
            None => println!("Index {}: No value", i),
        }
    }

    // Using map and unwrap_or
    let sum: i32 = numbers.iter()
        .filter_map(|&x| x)
        .sum();
    println!("Sum of all Some values: {}", sum);

    // Safe array access
    let array = vec![1, 2, 3, 4, 5];
    println!("Safe access to index 2: {:?}", safe_array_access(&array, 2));
    println!("Safe access to index 10: {:?}", safe_array_access(&array, 10));
}

fn demonstrate_custom_errors() {
    println!();
    println!("=== Custom Errors ===");
    
    let test_cases = vec![
        ("10", "2"),
        ("abc", "5"),
        ("10", "0"),
        ("999999", "999999"),
    ];

    for (a_str, b_str) in test_cases {
        match advanced_calculator(a_str, b_str) {
            Ok(result) => println!("{} / {} = {}", a_str, b_str, result),
            Err(e) => println!("{} / {} = Error: {}", a_str, b_str, e),
        }
    }
}

fn demonstrate_error_propagation() {
    println!();
    println!("=== Error Propagation ===");
    
    let inputs = vec!["5", "abc", "10", "def", "15"];
    
    for input in inputs {
        match process_number_chain(input) {
            Ok(result) => println!("Chain result for '{}': {}", input, result),
            Err(e) => println!("Chain error for '{}': {}", input, e),
        }
    }
}

fn demonstrate_panic_handling() {
    println!();
    println!("=== Panic Handling ===");
    
    // Demonstrate panic recovery (in a real scenario)
    println!("Attempting operations that might panic...");
    
    // Safe factorial calculation
    match safe_factorial(5) {
        Ok(result) => println!("5! = {}", result),
        Err(e) => println!("Factorial error: {}", e),
    }

    match safe_factorial(-1) {
        Ok(result) => println!("(-1)! = {}", result),
        Err(e) => println!("Factorial error: {}", e),
    }

    // Safe vector access
    let vec = vec![1, 2, 3];
    println!("Safe vector access:");
    println!("  Index 1: {:?}", safe_vector_access(&vec, 1));
    println!("  Index 5: {:?}", safe_vector_access(&vec, 5));
}

// Basic error handling functions
fn safe_division(a: i32, b: i32) -> Result<i32, &'static str> {
    if b == 0 {
        Err("Division by zero")
    } else {
        Ok(a / b)
    }
}

fn safe_parse_int(s: &str) -> Result<i32, ParseIntError> {
    s.parse::<i32>()
}

// Result type functions
fn add_numbers(a: i32, b: i32) -> Result<i32, CalculatorError> {
    a.checked_add(b).ok_or(CalculatorError::Overflow)
}

fn subtract_numbers(a: i32, b: i32) -> Result<i32, CalculatorError> {
    a.checked_sub(b).ok_or(CalculatorError::Overflow)
}

fn multiply_numbers(a: i32, b: i32) -> Result<i32, CalculatorError> {
    a.checked_mul(b).ok_or(CalculatorError::Overflow)
}

fn divide_numbers(a: i32, b: i32) -> Result<i32, CalculatorError> {
    if b == 0 {
        Err(CalculatorError::DivisionByZero)
    } else {
        a.checked_div(b).ok_or(CalculatorError::Overflow)
    }
}

// Option type functions
fn safe_array_access<T>(array: &[T], index: usize) -> Option<&T> {
    array.get(index)
}

// Custom error functions
fn advanced_calculator(a_str: &str, b_str: &str) -> Result<f64, CalculatorError> {
    let a: i32 = a_str.parse()?;
    let b: i32 = b_str.parse()?;
    
    if b == 0 {
        return Err(CalculatorError::DivisionByZero);
    }
    
    let result = a as f64 / b as f64;
    if result.is_infinite() || result.is_nan() {
        return Err(CalculatorError::Overflow);
    }
    
    Ok(result)
}

// Error propagation functions
fn process_number_chain(input: &str) -> Result<i32, CalculatorError> {
    let num: i32 = input.parse()?;
    let doubled = multiply_numbers(num, 2)?;
    let squared = multiply_numbers(doubled, doubled)?;
    let result = divide_numbers(squared, 4)?;
    Ok(result)
}

// Panic handling functions
fn safe_factorial(n: i32) -> Result<u64, CalculatorError> {
    if n < 0 {
        return Err(CalculatorError::InvalidInput("Factorial not defined for negative numbers".to_string()));
    }
    
    let mut result = 1u64;
    for i in 1..=n as u64 {
        result = result.checked_mul(i).ok_or(CalculatorError::Overflow)?;
    }
    Ok(result)
}

fn safe_vector_access<T>(vec: &[T], index: usize) -> Option<&T> {
    vec.get(index)
}

// ============================================================================
// EXPECTED OUTPUT:
// === Error Handling Demonstration ===
// This program demonstrates various error handling patterns in Rust
//
// === Basic Error Handling ===
// 10 / 2 = 5
// Error: Division by zero
// Parsed '123' as: 123
// Parse error: invalid digit found in string
//
// === Result Types ===
// 10 + 5 = 15
// 10 - 5 = 5
// 10 * 5 = 50
// 10 / 5 = 2
// 10 / 0 = Error: Division by zero is not allowed
// 999999 * 999999 = Error: Arithmetic overflow occurred
//
// === Option Types ===
// Index 0: 5
// Index 1: No value
// Index 2: 10
// Index 3: No value
// Index 4: 15
// Sum of all Some values: 30
// Safe access to index 2: Some(3)
// Safe access to index 10: None
//
// === Custom Errors ===
// 10 / 2 = 5.0
// abc / 5 = Error: Parse error: invalid digit found in string
// 10 / 0 = Error: Division by zero is not allowed
// 999999 / 999999 = 1.0
//
// === Error Propagation ===
// Chain result for '5': 25
// Chain error for 'abc': Parse error: invalid digit found in string
// Chain result for '10': 100
// Chain error for 'def': Parse error: invalid digit found in string
// Chain result for '15': 225
//
// === Panic Handling ===
// Attempting operations that might panic...
// 5! = 120
// Factorial error: Invalid input: Factorial not defined for negative numbers
// Safe vector access:
//   Index 1: Some(2)
//   Index 5: None
//
// Error handling demonstration complete!
// ============================================================================ 