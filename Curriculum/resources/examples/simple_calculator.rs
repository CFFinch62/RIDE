// ============================================================================
// SIMPLE CALCULATOR
// ============================================================================
// This program demonstrates basic arithmetic operations with input validation
// Shows: INPUT/OUTPUT, IF-THEN-ELSE, error handling, Result types
// ============================================================================

use std::io::{self, Write};

fn main() {
    println!("=== Simple Calculator ===");
    println!("This program performs basic arithmetic operations");
    println!();

    loop {
        // Get first number
        print!("Enter first number: ");
        io::stdout().flush().unwrap();
        
        let mut input = String::new();
        io::stdin().read_line(&mut input).unwrap();
        
        let num1: f64 = match input.trim().parse() {
            Ok(num) => num,
            Err(_) => {
                println!("Error: Invalid number!");
                continue;
            }
        };

        // Get operation
        print!("Enter operation (+, -, *, /, ^): ");
        io::stdout().flush().unwrap();
        
        let mut operation = String::new();
        io::stdin().read_line(&mut operation).unwrap();
        let operation = operation.trim();

        // Get second number
        print!("Enter second number: ");
        io::stdout().flush().unwrap();
        
        let mut input = String::new();
        io::stdin().read_line(&mut input).unwrap();
        
        let num2: f64 = match input.trim().parse() {
            Ok(num) => num,
            Err(_) => {
                println!("Error: Invalid number!");
                continue;
            }
        };

        // Perform calculation based on operation
        match operation {
            "+" => {
                let result = num1 + num2;
                println!("{:.2} + {:.2} = {:.2}", num1, num2, result);
            }
            "-" => {
                let result = num1 - num2;
                println!("{:.2} - {:.2} = {:.2}", num1, num2, result);
            }
            "*" => {
                let result = num1 * num2;
                println!("{:.2} * {:.2} = {:.2}", num1, num2, result);
            }
            "/" => {
                if num2 != 0.0 {
                    let result = num1 / num2;
                    println!("{:.2} / {:.2} = {:.2}", num1, num2, result);
                } else {
                    println!("Error: Division by zero!");
                }
            }
            "^" => {
                let result = num1.powf(num2);
                println!("{:.2} ^ {:.2} = {:.2}", num1, num2, result);
            }
            _ => {
                println!("Error: Invalid operation!");
            }
        }

        println!();
        print!("Continue? (y/n): ");
        io::stdout().flush().unwrap();
        
        let mut response = String::new();
        io::stdin().read_line(&mut response).unwrap();
        
        if response.trim().to_lowercase() != "y" {
            break;
        }
        println!();
    }

    println!("Thank you for using Simple Calculator!");
}

// ============================================================================
// EXPECTED OUTPUT:
// === Simple Calculator ===
// This program performs basic arithmetic operations
//
// Enter first number: 15
// Enter operation (+, -, *, /, ^): +
// Enter second number: 7
// 15.00 + 7.00 = 22.00
//
// Continue? (y/n): n
//
// Thank you for using Simple Calculator!
// ============================================================================ 