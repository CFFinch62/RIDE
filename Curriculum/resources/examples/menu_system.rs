// ============================================================================
// MENU SYSTEM
// ============================================================================
// This program demonstrates control structures and program flow
// Shows: IF-THEN-ELSE, functions, user interface design
// ============================================================================

use std::io::{self, Write};

fn main() {
    println!("=== Menu System ===");
    println!();

    loop {
        show_menu();
        print!("Enter your choice (1-5): ");
        io::stdout().flush().unwrap();
        
        let mut input = String::new();
        io::stdin().read_line(&mut input).unwrap();
        
        let choice: i32 = match input.trim().parse() {
            Ok(num) => num,
            Err(_) => {
                println!("Invalid choice! Please enter 1-5.");
                println!();
                continue;
            }
        };

        match choice {
            1 => personal_info(),
            2 => temperature_converter(),
            3 => math_quiz(),
            4 => display_help(),
            5 => {
                println!("Thank you for using the Menu System!");
                break;
            }
            _ => {
                println!("Invalid choice! Please enter 1-5.");
                println!();
            }
        }
    }
}

fn show_menu() {
    println!("=== Main Menu ===");
    println!("1. Personal Information");
    println!("2. Temperature Converter");
    println!("3. Simple Math Quiz");
    println!("4. Display Help");
    println!("5. Exit");
}

fn personal_info() {
    println!();
    println!("=== Personal Information ===");
    
    print!("Enter your name: ");
    io::stdout().flush().unwrap();
    let mut name = String::new();
    io::stdin().read_line(&mut name).unwrap();
    let name = name.trim();

    print!("Enter your age: ");
    io::stdout().flush().unwrap();
    let mut age_input = String::new();
    io::stdin().read_line(&mut age_input).unwrap();
    
    let age: i32 = match age_input.trim().parse() {
        Ok(num) => num,
        Err(_) => {
            println!("Invalid age entered!");
            return;
        }
    };

    if age < 0 {
        println!("Invalid age entered!");
    } else {
        println!("Hello {}!", name);
        println!("You are {} years old.", age);

        if age < 18 {
            println!("You are a minor.");
        } else if age < 65 {
            println!("You are an adult.");
        } else {
            println!("You are a senior citizen.");
        }
    }
}

fn temperature_converter() {
    println!();
    println!("=== Temperature Converter ===");
    
    print!("Enter temperature: ");
    io::stdout().flush().unwrap();
    let mut temp_input = String::new();
    io::stdin().read_line(&mut temp_input).unwrap();
    
    let temp: f64 = match temp_input.trim().parse() {
        Ok(num) => num,
        Err(_) => {
            println!("Invalid temperature!");
            return;
        }
    };

    print!("Enter unit (C for Celsius, F for Fahrenheit): ");
    io::stdout().flush().unwrap();
    let mut unit = String::new();
    io::stdin().read_line(&mut unit).unwrap();
    let unit = unit.trim().to_uppercase();

    match unit.as_str() {
        "C" => {
            let converted = (temp * 9.0 / 5.0) + 32.0;
            println!("{:.1}°C = {:.2}°F", temp, converted);
        }
        "F" => {
            let converted = (temp - 32.0) * 5.0 / 9.0;
            println!("{:.1}°F = {:.2}°C", temp, converted);
        }
        _ => {
            println!("Invalid unit! Use C or F.");
        }
    }
}

fn math_quiz() {
    println!();
    println!("=== Math Quiz ===");
    
    use rand::Rng;
    let mut rng = rand::thread_rng();
    let num1 = rng.gen_range(1..=10);
    let num2 = rng.gen_range(1..=10);
    let answer = num1 + num2;

    print!("What is {} + {}? ", num1, num2);
    io::stdout().flush().unwrap();
    
    let mut user_input = String::new();
    io::stdin().read_line(&mut user_input).unwrap();
    
    let user_answer: i32 = match user_input.trim().parse() {
        Ok(num) => num,
        Err(_) => {
            println!("Invalid answer!");
            return;
        }
    };

    if user_answer == answer {
        println!("Correct! Well done!");
    } else {
        println!("Incorrect. The answer is {}", answer);
    }
}

fn display_help() {
    println!();
    println!("=== Help ===");
    println!("This menu system demonstrates:");
    println!("- Control structures for menu selection");
    println!("- Function calls for modular code");
    println!("- Input validation and error handling");
    println!("- User interface design");
    println!();
    println!("Each menu option performs a different function:");
    println!("1. Collects and displays personal information");
    println!("2. Converts temperatures between units");
    println!("3. Presents a simple math quiz");
    println!("4. Shows this help information");
    println!("5. Exits the program");
}

// ============================================================================
// EXPECTED OUTPUT:
// === Menu System ===
//
// === Main Menu ===
// 1. Personal Information
// 2. Temperature Converter
// 3. Simple Math Quiz
// 4. Display Help
// 5. Exit
// Enter your choice (1-5): 1
//
// === Personal Information ===
// Enter your name: John
// Enter your age: 25
// Hello John!
// You are 25 years old.
// You are an adult.
//
// === Main Menu ===
// 1. Personal Information
// 2. Temperature Converter
// 3. Simple Math Quiz
// 4. Display Help
// 5. Exit
// Enter your choice (1-5): 5
// Thank you for using the Menu System!
// ============================================================================ 