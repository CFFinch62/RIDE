// ============================================================================
// MULTIPLICATION TABLE
// ============================================================================
// This program demonstrates nested loop patterns
// Shows: Nested loops, formatting, mathematical operations
// ============================================================================

use std::io::{self, Write};

fn main() {
    println!("=== Multiplication Table Generator ===");
    print!("Enter table size (1-12): ");
    io::stdout().flush().unwrap();
    
    let mut input = String::new();
    io::stdin().read_line(&mut input).unwrap();
    
    let size: i32 = match input.trim().parse() {
        Ok(num) => {
            if num < 1 || num > 12 {
                println!("Invalid size! Using default of 10.");
                10
            } else {
                num
            }
        }
        Err(_) => {
            println!("Invalid input! Using default of 10.");
            10
        }
    };

    println!();
    println!("=== {}x{} Multiplication Table ===", size, size);

    // Print header row
    print!("    ");
    for j in 1..=size {
        print!("{:3} ", j);
    }
    println!();

    // Print separator line
    print!("   +");
    for _j in 1..=size {
        print!("----");
    }
    println!();

    // Print table body
    for i in 1..=size {
        print!("{:2} |", i);
        for j in 1..=size {
            let product = i * j;
            print!("{:3} ", product);
        }
        println!();
    }

    println!();
    println!("=== Special Tables ===");

    // Square numbers table
    println!("Square Numbers:");
    for i in 1..=10 {
        let square = i * i;
        println!("{:2}² = {:3}", i, square);
    }

    println!();

    // Cube numbers table
    println!("Cube Numbers:");
    for i in 1..=10 {
        let cube = i * i * i;
        println!("{:2}³ = {:4}", i, cube);
    }

    println!();

    // Powers of 2 table
    println!("Powers of 2:");
    for i in 0..=10 {
        let power = 2_i32.pow(i as u32);
        println!("2^{:2} = {:4}", i, power);
    }

    println!();
    println!("Multiplication table demonstration complete!");
}

// ============================================================================
// EXPECTED OUTPUT:
// === Multiplication Table Generator ===
// Enter table size (1-12): 10
//
// === 10x10 Multiplication Table ===
//       1   2   3   4   5   6   7   8   9  10
//    +----------------------------------------
//  1 |  1   2   3   4   5   6   7   8   9  10
//  2 |  2   4   6   8  10  12  14  16  18  20
//  3 |  3   6   9  12  15  18  21  24  27  30
//  4 |  4   8  12  16  20  24  28  32  36  40
//  5 |  5  10  15  20  25  30  35  40  45  50
//  6 |  6  12  18  24  30  36  42  48  54  60
//  7 |  7  14  21  28  35  42  49  56  63  70
//  8 |  8  16  24  32  40  48  56  64  72  80
//  9 |  9  18  27  36  45  54  63  72  81  90
// 10 | 10  20  30  40  50  60  70  80  90 100
//
// === Special Tables ===
// Square Numbers:
//  1² =   1
//  2² =   4
//  3² =   9
//  4² =  16
//  5² =  25
//  6² =  36
//  7² =  49
//  8² =  64
//  9² =  81
// 10² = 100
//
// Cube Numbers:
//  1³ =    1
//  2³ =    8
//  3³ =   27
//  4³ =   64
//  5³ =  125
//  6³ =  216
//  7³ =  343
//  8³ =  512
//  9³ =  729
// 10³ = 1000
//
// Powers of 2:
// 2^ 0 =    1
// 2^ 1 =    2
// 2^ 2 =    4
// 2^ 3 =    8
// 2^ 4 =   16
// 2^ 5 =   32
// 2^ 6 =   64
// 2^ 7 =  128
// 2^ 8 =  256
// 2^ 9 =  512
// 2^10 = 1024
//
// Multiplication table demonstration complete!
// ============================================================================ 