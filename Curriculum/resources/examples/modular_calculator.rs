// ============================================================================
// MODULAR CALCULATOR
// ============================================================================
// This program demonstrates modular program design
// Shows: Module organization, function separation, clean architecture
// ============================================================================

use std::io::{self, Write};

// Calculator module
mod calculator {
    pub struct Calculator {
        memory: f64,
        history: Vec<String>,
    }

    impl Calculator {
        pub fn new() -> Self {
            Calculator {
                memory: 0.0,
                history: Vec::new(),
            }
        }

        pub fn add(&mut self, a: f64, b: f64) -> f64 {
            let result = a + b;
            self.add_to_history(&format!("{} + {} = {}", a, b, result));
            result
        }

        pub fn subtract(&mut self, a: f64, b: f64) -> f64 {
            let result = a - b;
            self.add_to_history(&format!("{} - {} = {}", a, b, result));
            result
        }

        pub fn multiply(&mut self, a: f64, b: f64) -> f64 {
            let result = a * b;
            self.add_to_history(&format!("{} * {} = {}", a, b, result));
            result
        }

        pub fn divide(&mut self, a: f64, b: f64) -> Result<f64, String> {
            if b == 0.0 {
                return Err("Division by zero is not allowed".to_string());
            }
            let result = a / b;
            self.add_to_history(&format!("{} / {} = {}", a, b, result));
            Ok(result)
        }

        pub fn power(&mut self, base: f64, exponent: f64) -> f64 {
            let result = base.powf(exponent);
            self.add_to_history(&format!("{} ^ {} = {}", base, exponent, result));
            result
        }

        pub fn square_root(&mut self, value: f64) -> Result<f64, String> {
            if value < 0.0 {
                return Err("Cannot calculate square root of negative number".to_string());
            }
            let result = value.sqrt();
            self.add_to_history(&format!("√{} = {}", value, result));
            Ok(result)
        }

        pub fn memory_store(&mut self, value: f64) {
            self.memory = value;
            self.add_to_history(&format!("Memory stored: {}", value));
        }

        pub fn memory_recall(&self) -> f64 {
            self.memory
        }

        pub fn memory_clear(&mut self) {
            self.memory = 0.0;
            self.add_to_history("Memory cleared".to_string());
        }

        pub fn get_history(&self) -> &[String] {
            &self.history
        }

        pub fn clear_history(&mut self) {
            self.history.clear();
        }

        fn add_to_history(&mut self, entry: &str) {
            self.history.push(entry.to_string());
        }
    }
}

// Math utilities module
mod math_utils {
    pub fn factorial(n: u64) -> u64 {
        if n <= 1 {
            1
        } else {
            n * factorial(n - 1)
        }
    }

    pub fn gcd(mut a: u64, mut b: u64) -> u64 {
        while b != 0 {
            let temp = b;
            b = a % b;
            a = temp;
        }
        a
    }

    pub fn lcm(a: u64, b: u64) -> u64 {
        (a * b) / gcd(a, b)
    }

    pub fn is_prime(n: u64) -> bool {
        if n < 2 {
            return false;
        }
        for i in 2..=(n as f64).sqrt() as u64 {
            if n % i == 0 {
                return false;
            }
        }
        true
    }

    pub fn fibonacci(n: u64) -> u64 {
        if n <= 1 {
            n
        } else {
            fibonacci(n - 1) + fibonacci(n - 2)
        }
    }
}

// Input validation module
mod validation {
    pub fn validate_number(input: &str) -> Result<f64, String> {
        input.trim().parse::<f64>()
            .map_err(|_| "Invalid number format".to_string())
    }

    pub fn validate_positive_number(input: &str) -> Result<f64, String> {
        let num = validate_number(input)?;
        if num < 0.0 {
            Err("Number must be positive".to_string())
        } else {
            Ok(num)
        }
    }

    pub fn validate_integer(input: &str) -> Result<i64, String> {
        input.trim().parse::<i64>()
            .map_err(|_| "Invalid integer format".to_string())
    }

    pub fn validate_positive_integer(input: &str) -> Result<u64, String> {
        let num = validate_integer(input)?;
        if num < 0 {
            Err("Integer must be positive".to_string())
        } else {
            Ok(num as u64)
        }
    }
}

// Display module
mod display {
    use std::io::{self, Write};

    pub fn show_menu() {
        println!("=== Modular Calculator ===");
        println!("1. Basic Operations");
        println!("2. Advanced Operations");
        println!("3. Memory Operations");
        println!("4. Math Utilities");
        println!("5. View History");
        println!("6. Clear History");
        println!("7. Exit");
    }

    pub fn show_basic_operations() {
        println!();
        println!("=== Basic Operations ===");
        println!("1. Addition");
        println!("2. Subtraction");
        println!("3. Multiplication");
        println!("4. Division");
        println!("5. Back to main menu");
    }

    pub fn show_advanced_operations() {
        println!();
        println!("=== Advanced Operations ===");
        println!("1. Power");
        println!("2. Square Root");
        println!("3. Back to main menu");
    }

    pub fn show_memory_operations() {
        println!();
        println!("=== Memory Operations ===");
        println!("1. Store in Memory");
        println!("2. Recall from Memory");
        println!("3. Clear Memory");
        println!("4. Back to main menu");
    }

    pub fn show_math_utilities() {
        println!();
        println!("=== Math Utilities ===");
        println!("1. Factorial");
        println!("2. Greatest Common Divisor");
        println!("3. Least Common Multiple");
        println!("4. Check if Prime");
        println!("5. Fibonacci Number");
        println!("6. Back to main menu");
    }

    pub fn get_input(prompt: &str) -> String {
        print!("{}", prompt);
        io::stdout().flush().unwrap();
        
        let mut input = String::new();
        io::stdin().read_line(&mut input).unwrap();
        input.trim().to_string()
    }

    pub fn display_result(operation: &str, result: f64) {
        println!("{} = {}", operation, result);
    }

    pub fn display_error(message: &str) {
        println!("Error: {}", message);
    }
}

fn main() {
    let mut calculator = calculator::Calculator::new();
    
    loop {
        display::show_menu();
        let choice = display::get_input("Enter your choice (1-7): ");
        
        match choice.as_str() {
            "1" => handle_basic_operations(&mut calculator),
            "2" => handle_advanced_operations(&mut calculator),
            "3" => handle_memory_operations(&mut calculator),
            "4" => handle_math_utilities(),
            "5" => view_history(&calculator),
            "6" => clear_history(&mut calculator),
            "7" => {
                println!("Thank you for using Modular Calculator!");
                break;
            }
            _ => {
                display::display_error("Invalid choice. Please enter 1-7.");
            }
        }
    }
}

fn handle_basic_operations(calc: &mut calculator::Calculator) {
    loop {
        display::show_basic_operations();
        let choice = display::get_input("Enter your choice (1-5): ");
        
        match choice.as_str() {
            "1" => perform_addition(calc),
            "2" => perform_subtraction(calc),
            "3" => perform_multiplication(calc),
            "4" => perform_division(calc),
            "5" => break,
            _ => {
                display::display_error("Invalid choice. Please enter 1-5.");
            }
        }
    }
}

fn handle_advanced_operations(calc: &mut calculator::Calculator) {
    loop {
        display::show_advanced_operations();
        let choice = display::get_input("Enter your choice (1-3): ");
        
        match choice.as_str() {
            "1" => perform_power(calc),
            "2" => perform_square_root(calc),
            "3" => break,
            _ => {
                display::display_error("Invalid choice. Please enter 1-3.");
            }
        }
    }
}

fn handle_memory_operations(calc: &mut calculator::Calculator) {
    loop {
        display::show_memory_operations();
        let choice = display::get_input("Enter your choice (1-4): ");
        
        match choice.as_str() {
            "1" => {
                let input = display::get_input("Enter value to store: ");
                match validation::validate_number(&input) {
                    Ok(value) => {
                        calc.memory_store(value);
                        println!("Value {} stored in memory", value);
                    }
                    Err(e) => display::display_error(&e),
                }
            }
            "2" => {
                let value = calc.memory_recall();
                println!("Memory value: {}", value);
            }
            "3" => {
                calc.memory_clear();
                println!("Memory cleared");
            }
            "4" => break,
            _ => {
                display::display_error("Invalid choice. Please enter 1-4.");
            }
        }
    }
}

fn handle_math_utilities() {
    loop {
        display::show_math_utilities();
        let choice = display::get_input("Enter your choice (1-6): ");
        
        match choice.as_str() {
            "1" => {
                let input = display::get_input("Enter number for factorial: ");
                match validation::validate_positive_integer(&input) {
                    Ok(n) => {
                        let result = math_utils::factorial(n);
                        println!("{}! = {}", n, result);
                    }
                    Err(e) => display::display_error(&e),
                }
            }
            "2" => {
                let a_input = display::get_input("Enter first number: ");
                let b_input = display::get_input("Enter second number: ");
                match (validation::validate_positive_integer(&a_input), 
                       validation::validate_positive_integer(&b_input)) {
                    (Ok(a), Ok(b)) => {
                        let result = math_utils::gcd(a, b);
                        println!("GCD({}, {}) = {}", a, b, result);
                    }
                    (Err(e), _) | (_, Err(e)) => display::display_error(&e),
                }
            }
            "3" => {
                let a_input = display::get_input("Enter first number: ");
                let b_input = display::get_input("Enter second number: ");
                match (validation::validate_positive_integer(&a_input), 
                       validation::validate_positive_integer(&b_input)) {
                    (Ok(a), Ok(b)) => {
                        let result = math_utils::lcm(a, b);
                        println!("LCM({}, {}) = {}", a, b, result);
                    }
                    (Err(e), _) | (_, Err(e)) => display::display_error(&e),
                }
            }
            "4" => {
                let input = display::get_input("Enter number to check: ");
                match validation::validate_positive_integer(&input) {
                    Ok(n) => {
                        let is_prime = math_utils::is_prime(n);
                        println!("{} is {}prime", n, if is_prime { "" } else { "not " });
                    }
                    Err(e) => display::display_error(&e),
                }
            }
            "5" => {
                let input = display::get_input("Enter position in Fibonacci sequence: ");
                match validation::validate_positive_integer(&input) {
                    Ok(n) => {
                        let result = math_utils::fibonacci(n);
                        println!("Fibonacci({}) = {}", n, result);
                    }
                    Err(e) => display::display_error(&e),
                }
            }
            "6" => break,
            _ => {
                display::display_error("Invalid choice. Please enter 1-6.");
            }
        }
    }
}

fn view_history(calc: &calculator::Calculator) {
    println!();
    println!("=== Calculation History ===");
    let history = calc.get_history();
    if history.is_empty() {
        println!("No calculations performed yet.");
    } else {
        for (i, entry) in history.iter().enumerate() {
            println!("{}. {}", i + 1, entry);
        }
    }
}

fn clear_history(calc: &mut calculator::Calculator) {
    calc.clear_history();
    println!("History cleared");
}

fn perform_addition(calc: &mut calculator::Calculator) {
    let a_input = display::get_input("Enter first number: ");
    let b_input = display::get_input("Enter second number: ");
    
    match (validation::validate_number(&a_input), validation::validate_number(&b_input)) {
        (Ok(a), Ok(b)) => {
            let result = calc.add(a, b);
            display::display_result(&format!("{} + {}", a, b), result);
        }
        (Err(e), _) | (_, Err(e)) => display::display_error(&e),
    }
}

fn perform_subtraction(calc: &mut calculator::Calculator) {
    let a_input = display::get_input("Enter first number: ");
    let b_input = display::get_input("Enter second number: ");
    
    match (validation::validate_number(&a_input), validation::validate_number(&b_input)) {
        (Ok(a), Ok(b)) => {
            let result = calc.subtract(a, b);
            display::display_result(&format!("{} - {}", a, b), result);
        }
        (Err(e), _) | (_, Err(e)) => display::display_error(&e),
    }
}

fn perform_multiplication(calc: &mut calculator::Calculator) {
    let a_input = display::get_input("Enter first number: ");
    let b_input = display::get_input("Enter second number: ");
    
    match (validation::validate_number(&a_input), validation::validate_number(&b_input)) {
        (Ok(a), Ok(b)) => {
            let result = calc.multiply(a, b);
            display::display_result(&format!("{} * {}", a, b), result);
        }
        (Err(e), _) | (_, Err(e)) => display::display_error(&e),
    }
}

fn perform_division(calc: &mut calculator::Calculator) {
    let a_input = display::get_input("Enter first number: ");
    let b_input = display::get_input("Enter second number: ");
    
    match (validation::validate_number(&a_input), validation::validate_number(&b_input)) {
        (Ok(a), Ok(b)) => {
            match calc.divide(a, b) {
                Ok(result) => display::display_result(&format!("{} / {}", a, b), result),
                Err(e) => display::display_error(&e),
            }
        }
        (Err(e), _) | (_, Err(e)) => display::display_error(&e),
    }
}

fn perform_power(calc: &mut calculator::Calculator) {
    let base_input = display::get_input("Enter base: ");
    let exp_input = display::get_input("Enter exponent: ");
    
    match (validation::validate_number(&base_input), validation::validate_number(&exp_input)) {
        (Ok(base), Ok(exp)) => {
            let result = calc.power(base, exp);
            display::display_result(&format!("{} ^ {}", base, exp), result);
        }
        (Err(e), _) | (_, Err(e)) => display::display_error(&e),
    }
}

fn perform_square_root(calc: &mut calculator::Calculator) {
    let input = display::get_input("Enter number: ");
    
    match validation::validate_number(&input) {
        Ok(value) => {
            match calc.square_root(value) {
                Ok(result) => display::display_result(&format!("√{}", value), result),
                Err(e) => display::display_error(&e),
            }
        }
        Err(e) => display::display_error(&e),
    }
}

// ============================================================================
// EXPECTED OUTPUT:
// === Modular Calculator ===
// 1. Basic Operations
// 2. Advanced Operations
// 3. Memory Operations
// 4. Math Utilities
// 5. View History
// 6. Clear History
// 7. Exit
// Enter your choice (1-7): 1
//
// === Basic Operations ===
// 1. Addition
// 2. Subtraction
// 3. Multiplication
// 4. Division
// 5. Back to main menu
// Enter your choice (1-5): 1
// Enter first number: 10
// Enter second number: 5
// 10 + 5 = 15
//
// === Basic Operations ===
// 1. Addition
// 2. Subtraction
// 3. Multiplication
// 4. Division
// 5. Back to main menu
// Enter your choice (1-5): 5
//
// === Modular Calculator ===
// 1. Basic Operations
// 2. Advanced Operations
// 3. Memory Operations
// 4. Math Utilities
// 5. View History
// 6. Clear History
// 7. Exit
// Enter your choice (1-7): 5
//
// === Calculation History ===
// 1. 10 + 5 = 15
//
// === Modular Calculator ===
// 1. Basic Operations
// 2. Advanced Operations
// 3. Memory Operations
// 4. Math Utilities
// 5. View History
// 6. Clear History
// 7. Exit
// Enter your choice (1-7): 7
// Thank you for using Modular Calculator!
// ============================================================================ 