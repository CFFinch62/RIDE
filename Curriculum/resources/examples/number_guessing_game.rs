// ============================================================================
// NUMBER GUESSING GAME
// ============================================================================
// This program demonstrates control structures, loops, and random numbers
// Shows: rand crate, while loops, if-then-else, input validation, Result types
// ============================================================================

use std::io::{self, Write};
use rand::Rng;

fn main() {
    println!("=== Number Guessing Game ===");
    println!("I'm thinking of a number between 1 and 100.");
    println!("You have 10 attempts to guess it.");
    println!();

    // Initialize game variables
    let max_attempts = 10;
    let mut attempts = 0;
    let mut game_won = false;

    // Generate random number between 1 and 100
    let mut rng = rand::thread_rng();
    let secret_number = rng.gen_range(1..=100);

    while attempts < max_attempts && !game_won {
        attempts += 1;
        print!("Attempt {} of {}: ", attempts, max_attempts);
        io::stdout().flush().unwrap();
        
        let mut input = String::new();
        io::stdin().read_line(&mut input).unwrap();
        
        let guess: i32 = match input.trim().parse() {
            Ok(num) => num,
            Err(_) => {
                println!("Please enter a valid number.");
                attempts -= 1; // Don't count invalid attempts
                continue;
            }
        };

        // Validate input range
        if guess < 1 || guess > 100 {
            println!("Please enter a number between 1 and 100.");
            attempts -= 1; // Don't count invalid attempts
        } else {
            // Check guess
            if guess == secret_number {
                println!("Congratulations! You guessed it in {} attempts!", attempts);
                game_won = true;
            } else if guess < secret_number {
                println!("Too low! Try a higher number.");
            } else {
                println!("Too high! Try a lower number.");
            }
            
            // Give hint every 3 attempts
            if attempts % 3 == 0 && !game_won {
                if secret_number % 2 == 0 {
                    println!("Hint: The number is even.");
                } else {
                    println!("Hint: The number is odd.");
                }
            }
        }
        println!();
    }

    if !game_won {
        println!("Game Over! The number was {}", secret_number);
    }

    println!("Thanks for playing!");
}

// ============================================================================
// EXPECTED OUTPUT:
// === Number Guessing Game ===
// I'm thinking of a number between 1 and 100.
// You have 10 attempts to guess it.
//
// Attempt 1 of 10: 50
// Too high! Try a lower number.
//
// Attempt 2 of 10: 25
// Too low! Try a higher number.
//
// Attempt 3 of 10: 37
// Too low! Try a higher number.
// Hint: The number is even.
//
// Attempt 4 of 10: 42
// Congratulations! You guessed it in 4 attempts!
//
// Thanks for playing!
// ============================================================================ 