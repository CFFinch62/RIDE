// ============================================================================
// FIBONACCI SEQUENCE
// ============================================================================
// This program demonstrates mathematical sequences with loops
// Shows: Mathematical sequences, loops, vector operations, recursion
// ============================================================================

use std::io::{self, Write};

fn main() {
    println!("=== Fibonacci Sequence Generator ===");
    print!("Enter number of terms (1-50): ");
    io::stdout().flush().unwrap();
    
    let mut input = String::new();
    io::stdin().read_line(&mut input).unwrap();
    
    let n: usize = match input.trim().parse() {
        Ok(num) => {
            if num < 1 || num > 50 {
                println!("Invalid input! Using default of 20 terms.");
                20
            } else {
                num
            }
        }
        Err(_) => {
            println!("Invalid input! Using default of 20 terms.");
            20
        }
    };

    println!();
    println!("=== Fibonacci Sequence ({} terms) ===", n);

    // Method 1: Iterative approach
    println!("1. Iterative Method:");
    let fib_iterative = fibonacci_iterative(n);
    for (i, &num) in fib_iterative.iter().enumerate() {
        print!("F({}) = {:>8}", i, num);
        if (i + 1) % 4 == 0 {
            println!();
        } else {
            print!("  ");
        }
    }
    if n % 4 != 0 {
        println!();
    }

    println!();
    println!("2. Recursive Method (first 15 terms):");
    for i in 0..std::cmp::min(15, n) {
        let fib = fibonacci_recursive(i);
        print!("F({}) = {:>8}", i, fib);
        if (i + 1) % 4 == 0 {
            println!();
        } else {
            print!("  ");
        }
    }
    if std::cmp::min(15, n) % 4 != 0 {
        println!();
    }

    println!();
    println!("3. Sequence Analysis:");
    
    // Calculate ratios
    if n >= 3 {
        println!("Golden Ratio Approximations:");
        for i in 2..std::cmp::min(20, n) {
            let ratio = fib_iterative[i] as f64 / fib_iterative[i-1] as f64;
            println!("F({})/F({}) = {:.6}", i, i-1, ratio);
        }
    }

    // Find largest Fibonacci number
    let max_fib = fib_iterative.iter().max().unwrap();
    println!("Largest Fibonacci number: {}", max_fib);

    // Count even and odd numbers
    let even_count = fib_iterative.iter().filter(|&&x| x % 2 == 0).count();
    let odd_count = n - even_count;
    println!("Even numbers: {}", even_count);
    println!("Odd numbers: {}", odd_count);

    // Sum of all numbers
    let sum: u64 = fib_iterative.iter().sum();
    println!("Sum of all numbers: {}", sum);

    println!();
    println!("Fibonacci sequence demonstration complete!");
}

fn fibonacci_iterative(n: usize) -> Vec<u64> {
    let mut fib = Vec::with_capacity(n);
    
    if n >= 1 {
        fib.push(0);
    }
    if n >= 2 {
        fib.push(1);
    }
    
    for i in 2..n {
        let next = fib[i-1] + fib[i-2];
        fib.push(next);
    }
    
    fib
}

fn fibonacci_recursive(n: usize) -> u64 {
    match n {
        0 => 0,
        1 => 1,
        _ => fibonacci_recursive(n-1) + fibonacci_recursive(n-2),
    }
}

// ============================================================================
// EXPECTED OUTPUT:
// === Fibonacci Sequence Generator ===
// Enter number of terms (1-50): 20
//
// === Fibonacci Sequence (20 terms) ===
// 1. Iterative Method:
// F(0) =        0  F(1) =        1  F(2) =        1  F(3) =        2
// F(4) =        3  F(5) =        5  F(6) =        8  F(7) =       13
// F(8) =       21  F(9) =       34  F(10) =       55  F(11) =       89
// F(12) =      144  F(13) =      233  F(14) =      377  F(15) =      610
// F(16) =      987  F(17) =     1597  F(18) =     2584  F(19) =     4181
//
// 2. Recursive Method (first 15 terms):
// F(0) =        0  F(1) =        1  F(2) =        1  F(3) =        2
// F(4) =        3  F(5) =        5  F(6) =        8  F(7) =       13
// F(8) =       21  F(9) =       34  F(10) =       55  F(11) =       89
// F(12) =      144  F(13) =      233  F(14) =      377
//
// 3. Sequence Analysis:
// Golden Ratio Approximations:
// F(2)/F(1) = 1.000000
// F(3)/F(2) = 2.000000
// F(4)/F(3) = 1.500000
// F(5)/F(4) = 1.666667
// F(6)/F(5) = 1.600000
// F(7)/F(6) = 1.625000
// F(8)/F(7) = 1.615385
// F(9)/F(8) = 1.619048
// F(10)/F(9) = 1.617647
// F(11)/F(10) = 1.618182
// F(12)/F(11) = 1.617978
// F(13)/F(12) = 1.618056
// F(14)/F(13) = 1.618026
// F(15)/F(14) = 1.618037
// F(16)/F(15) = 1.618033
// F(17)/F(16) = 1.618034
// F(18)/F(17) = 1.618034
// F(19)/F(18) = 1.618034
// Largest Fibonacci number: 4181
// Even numbers: 7
// Odd numbers: 13
// Sum of all numbers: 10945
//
// Fibonacci sequence demonstration complete!
// ============================================================================ 