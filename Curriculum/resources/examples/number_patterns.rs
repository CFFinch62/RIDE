// ============================================================================
// NUMBER PATTERNS
// ============================================================================
// This program demonstrates for loops and nested loops
// Shows: For loops, nested loops, pattern generation
// ============================================================================

use std::io::{self, Write};

fn main() {
    println!("=== Number Patterns ===");
    print!("Enter number of rows (1-10): ");
    io::stdout().flush().unwrap();
    
    let mut input = String::new();
    io::stdin().read_line(&mut input).unwrap();
    
    let rows: i32 = match input.trim().parse() {
        Ok(num) => {
            if num < 1 || num > 10 {
                println!("Invalid input! Using default of 5 rows.");
                5
            } else {
                num
            }
        }
        Err(_) => {
            println!("Invalid input! Using default of 5 rows.");
            5
        }
    };

    // Pattern 1: Right triangle of numbers
    println!();
    println!("Pattern 1: Right Triangle");
    for i in 1..=rows {
        for j in 1..=i {
            print!("{} ", j);
        }
        println!();
    }

    // Pattern 2: Inverted right triangle
    println!();
    println!("Pattern 2: Inverted Right Triangle");
    for i in (1..=rows).rev() {
        for j in 1..=i {
            print!("{} ", j);
        }
        println!();
    }

    // Pattern 3: Number pyramid
    println!();
    println!("Pattern 3: Number Pyramid");
    for i in 1..=rows {
        // Print spaces for alignment
        for _j in 1..=(rows - i) {
            print!("  ");
        }
        // Print numbers
        for j in 1..=i {
            print!("{} ", j);
        }
        // Print numbers in reverse (excluding the last one)
        for j in (1..i).rev() {
            print!("{} ", j);
        }
        println!();
    }

    // Pattern 4: Multiplication table
    println!();
    println!("Pattern 4: Multiplication Table");
    print!("   "); // Header spacing
    for j in 1..=10 {
        print!("{}  ", j);
    }
    println!();

    for i in 1..=10 {
        print!("{}  ", i); // Row header
        for j in 1..=10 {
            let product = i * j;
            if product < 10 {
                print!(" {} ", product);
            } else {
                print!("{} ", product);
            }
        }
        println!();
    }

    // Pattern 5: Fibonacci triangle
    println!();
    println!("Pattern 5: Fibonacci Triangle");
    for i in 1..=rows {
        let mut a = 0;
        let mut b = 1;
        for _j in 1..=i {
            print!("{} ", b);
            let c = a + b;
            a = b;
            b = c;
        }
        println!();
    }

    println!();
    println!("Pattern demonstration complete!");
}

// ============================================================================
// EXPECTED OUTPUT:
// === Number Patterns ===
// Enter number of rows (1-10): 5
//
// Pattern 1: Right Triangle
// 1
// 1 2
// 1 2 3
// 1 2 3 4
// 1 2 3 4 5
//
// Pattern 2: Inverted Right Triangle
// 1 2 3 4 5
// 1 2 3 4
// 1 2 3
// 1 2
// 1
//
// Pattern 3: Number Pyramid
//     1
//   1 2 1
// 1 2 3 2 1
//
// Pattern 4: Multiplication Table
//    1  2  3  4  5  6  7  8  9 10
// 1  1  2  3  4  5  6  7  8  9 10
// 2  2  4  6  8 10 12 14 16 18 20
// 3  3  6  9 12 15 18 21 24 27 30
// 4  4  8 12 16 20 24 28 32 36 40
// 5  5 10 15 20 25 30 35 40 45 50
//
// Pattern 5: Fibonacci Triangle
// 1
// 1 1
// 1 1 2
// 1 1 2 3
// 1 1 2 3 5
//
// Pattern demonstration complete!
// ============================================================================ 