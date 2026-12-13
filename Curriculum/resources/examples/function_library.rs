// ============================================================================
// FUNCTION LIBRARY
// ============================================================================
// This program demonstrates common mathematical functions
// Shows: Function definitions, mathematical operations, modular design
// ============================================================================

use std::io::{self, Write};

fn main() {
    println!("=== Function Library Demo ===");
    println!("This program demonstrates various mathematical functions");
    println!();

    loop {
        show_menu();
        print!("Enter your choice (1-8): ");
        io::stdout().flush().unwrap();
        
        let mut input = String::new();
        io::stdin().read_line(&mut input).unwrap();
        
        let choice: i32 = match input.trim().parse() {
            Ok(num) => num,
            Err(_) => {
                println!("Invalid choice! Please enter 1-8.");
                println!();
                continue;
            }
        };

        match choice {
            1 => demonstrate_basic_math(),
            2 => demonstrate_trigonometry(),
            3 => demonstrate_statistics(),
            4 => demonstrate_number_theory(),
            5 => demonstrate_geometry(),
            6 => demonstrate_series(),
            7 => demonstrate_utilities(),
            8 => {
                println!("Thank you for using Function Library!");
                break;
            }
            _ => {
                println!("Invalid choice! Please enter 1-8.");
                println!();
            }
        }
    }
}

fn show_menu() {
    println!("=== Function Library Menu ===");
    println!("1. Basic Mathematics");
    println!("2. Trigonometry");
    println!("3. Statistics");
    println!("4. Number Theory");
    println!("5. Geometry");
    println!("6. Series and Sequences");
    println!("7. Utility Functions");
    println!("8. Exit");
}

fn demonstrate_basic_math() {
    println!();
    println!("=== Basic Mathematics ===");
    
    let a = 15.0;
    let b = 7.0;
    
    println!("a = {}, b = {}", a, b);
    println!("Addition: {} + {} = {}", a, b, add(a, b));
    println!("Subtraction: {} - {} = {}", a, b, subtract(a, b));
    println!("Multiplication: {} * {} = {}", a, b, multiply(a, b));
    println!("Division: {} / {} = {:.2}", a, b, divide(a, b));
    println!("Power: {} ^ {} = {:.2}", a, b, power(a, b));
    println!("Square root of {}: {:.2}", a, square_root(a));
    println!("Absolute value of -{}: {}", a, absolute_value(-a));
    println!("Floor of {}: {}", a + 0.7, floor(a + 0.7));
    println!("Ceiling of {}: {}", a + 0.3, ceiling(a + 0.3));
    println!("Round {}: {}", a + 0.5, round(a + 0.5));
}

fn demonstrate_trigonometry() {
    println!();
    println!("=== Trigonometry ===");
    
    let angle_deg = 45.0;
    let angle_rad = degrees_to_radians(angle_deg);
    
    println!("Angle: {}° = {:.4} radians", angle_deg, angle_rad);
    println!("sin({}°) = {:.4}", angle_deg, sine(angle_rad));
    println!("cos({}°) = {:.4}", angle_deg, cosine(angle_rad));
    println!("tan({}°) = {:.4}", angle_deg, tangent(angle_rad));
    println!("arcsin(0.5) = {:.2}°", radians_to_degrees(arcsine(0.5)));
    println!("arccos(0.5) = {:.2}°", radians_to_degrees(arccosine(0.5)));
    println!("arctan(1) = {:.2}°", radians_to_degrees(arctangent(1.0)));
}

fn demonstrate_statistics() {
    println!();
    println!("=== Statistics ===");
    
    let numbers = vec![12.0, 15.0, 18.0, 22.0, 25.0, 28.0, 30.0];
    println!("Data: {:?}", numbers);
    
    println!("Mean: {:.2}", mean(&numbers));
    println!("Median: {:.2}", median(&numbers));
    println!("Mode: {:?}", mode(&numbers));
    println!("Variance: {:.2}", variance(&numbers));
    println!("Standard Deviation: {:.2}", standard_deviation(&numbers));
    println!("Sum: {:.2}", sum(&numbers));
    println!("Product: {:.2}", product(&numbers));
}

fn demonstrate_number_theory() {
    println!();
    println!("=== Number Theory ===");
    
    let n = 28;
    println!("Number: {}", n);
    println!("Is prime: {}", is_prime(n));
    println!("Factors: {:?}", factors(n));
    println!("Prime factors: {:?}", prime_factors(n));
    println!("Sum of factors: {}", sum_of_factors(n));
    println!("Is perfect: {}", is_perfect(n));
    println!("Factorial: {}", factorial(n as u64));
    println!("GCD of {} and 16: {}", n, gcd(n, 16));
    println!("LCM of {} and 16: {}", n, lcm(n, 16));
}

fn demonstrate_geometry() {
    println!();
    println!("=== Geometry ===");
    
    let radius = 5.0;
    let length = 8.0;
    let width = 6.0;
    let height = 4.0;
    
    println!("Circle (radius = {}):", radius);
    println!("  Area: {:.2}", circle_area(radius));
    println!("  Circumference: {:.2}", circle_circumference(radius));
    
    println!("Rectangle ({} x {}):", length, width);
    println!("  Area: {:.2}", rectangle_area(length, width));
    println!("  Perimeter: {:.2}", rectangle_perimeter(length, width));
    
    println!("Triangle (base = {}, height = {}):", width, height);
    println!("  Area: {:.2}", triangle_area(width, height));
    
    println!("Sphere (radius = {}):", radius);
    println!("  Volume: {:.2}", sphere_volume(radius));
    println!("  Surface area: {:.2}", sphere_surface_area(radius));
}

fn demonstrate_series() {
    println!();
    println!("=== Series and Sequences ===");
    
    let n = 10;
    println!("Arithmetic sequence (first 10 terms):");
    let arithmetic = arithmetic_sequence(2.0, 3.0, n);
    println!("  {:?}", arithmetic);
    println!("  Sum: {:.2}", arithmetic_sum(2.0, 3.0, n));
    
    println!("Geometric sequence (first 10 terms):");
    let geometric = geometric_sequence(2.0, 2.0, n);
    println!("  {:?}", geometric);
    println!("  Sum: {:.2}", geometric_sum(2.0, 2.0, n));
    
    println!("Fibonacci sequence (first 10 terms):");
    let fibonacci = fibonacci_sequence(n);
    println!("  {:?}", fibonacci);
}

fn demonstrate_utilities() {
    println!();
    println!("=== Utility Functions ===");
    
    let num = 12345;
    println!("Number: {}", num);
    println!("Number of digits: {}", count_digits(num));
    println!("Reversed: {}", reverse_number(num));
    println!("Is palindrome: {}", is_palindrome(num));
    println!("Binary: {}", to_binary(num));
    println!("Hexadecimal: {}", to_hexadecimal(num));
    
    let text = "Hello, World!";
    println!("Text: '{}'", text);
    println!("Length: {}", string_length(text));
    println!("Uppercase: '{}'", to_uppercase(text));
    println!("Lowercase: '{}'", to_lowercase(text));
    println!("Reversed: '{}'", reverse_string(text));
}

// Basic mathematical functions
fn add(a: f64, b: f64) -> f64 { a + b }
fn subtract(a: f64, b: f64) -> f64 { a - b }
fn multiply(a: f64, b: f64) -> f64 { a * b }
fn divide(a: f64, b: f64) -> f64 { a / b }
fn power(a: f64, b: f64) -> f64 { a.powf(b) }
fn square_root(a: f64) -> f64 { a.sqrt() }
fn absolute_value(a: f64) -> f64 { a.abs() }
fn floor(a: f64) -> f64 { a.floor() }
fn ceiling(a: f64) -> f64 { a.ceil() }
fn round(a: f64) -> f64 { a.round() }

// Trigonometric functions
fn degrees_to_radians(degrees: f64) -> f64 { degrees * std::f64::consts::PI / 180.0 }
fn radians_to_degrees(radians: f64) -> f64 { radians * 180.0 / std::f64::consts::PI }
fn sine(radians: f64) -> f64 { radians.sin() }
fn cosine(radians: f64) -> f64 { radians.cos() }
fn tangent(radians: f64) -> f64 { radians.tan() }
fn arcsine(x: f64) -> f64 { x.asin() }
fn arccosine(x: f64) -> f64 { x.acos() }
fn arctangent(x: f64) -> f64 { x.atan() }

// Statistical functions
fn mean(numbers: &[f64]) -> f64 { numbers.iter().sum::<f64>() / numbers.len() as f64 }
fn median(numbers: &[f64]) -> f64 {
    let mut sorted = numbers.to_vec();
    sorted.sort_by(|a, b| a.partial_cmp(b).unwrap());
    let n = sorted.len();
    if n % 2 == 0 { (sorted[n/2 - 1] + sorted[n/2]) / 2.0 } else { sorted[n/2] }
}
fn mode(numbers: &[f64]) -> Vec<f64> {
    let mut frequency = std::collections::HashMap::new();
    for &num in numbers { *frequency.entry(num).or_insert(0) += 1; }
    let max_freq = frequency.values().max().unwrap();
    frequency.into_iter().filter(|(_, count)| count == max_freq).map(|(value, _)| value).collect()
}
fn variance(numbers: &[f64]) -> f64 {
    let mean_val = mean(numbers);
    numbers.iter().map(|&x| (x - mean_val).powi(2)).sum::<f64>() / numbers.len() as f64
}
fn standard_deviation(numbers: &[f64]) -> f64 { variance(numbers).sqrt() }
fn sum(numbers: &[f64]) -> f64 { numbers.iter().sum() }
fn product(numbers: &[f64]) -> f64 { numbers.iter().product() }

// Number theory functions
fn is_prime(n: i32) -> bool {
    if n < 2 { return false; }
    for i in 2..=(n as f64).sqrt() as i32 {
        if n % i == 0 { return false; }
    }
    true
}
fn factors(n: i32) -> Vec<i32> {
    (1..=n).filter(|&i| n % i == 0).collect()
}
fn prime_factors(n: i32) -> Vec<i32> {
    let mut factors = Vec::new();
    let mut num = n;
    let mut divisor = 2;
    while num > 1 {
        while num % divisor == 0 {
            factors.push(divisor);
            num /= divisor;
        }
        divisor += 1;
    }
    factors
}
fn sum_of_factors(n: i32) -> i32 { factors(n).iter().sum() }
fn is_perfect(n: i32) -> bool { sum_of_factors(n) == 2 * n }
fn factorial(n: u64) -> u64 { if n <= 1 { 1 } else { n * factorial(n - 1) } }
fn gcd(mut a: i32, mut b: i32) -> i32 {
    while b != 0 { let temp = b; b = a % b; a = temp; }
    a
}
fn lcm(a: i32, b: i32) -> i32 { (a * b).abs() / gcd(a, b) }

// Geometry functions
fn circle_area(radius: f64) -> f64 { std::f64::consts::PI * radius * radius }
fn circle_circumference(radius: f64) -> f64 { 2.0 * std::f64::consts::PI * radius }
fn rectangle_area(length: f64, width: f64) -> f64 { length * width }
fn rectangle_perimeter(length: f64, width: f64) -> f64 { 2.0 * (length + width) }
fn triangle_area(base: f64, height: f64) -> f64 { 0.5 * base * height }
fn sphere_volume(radius: f64) -> f64 { (4.0 / 3.0) * std::f64::consts::PI * radius.powi(3) }
fn sphere_surface_area(radius: f64) -> f64 { 4.0 * std::f64::consts::PI * radius * radius }

// Series functions
fn arithmetic_sequence(a: f64, d: f64, n: usize) -> Vec<f64> {
    (0..n).map(|i| a + i as f64 * d).collect()
}
fn arithmetic_sum(a: f64, d: f64, n: usize) -> f64 { n as f64 * (2.0 * a + (n - 1) as f64 * d) / 2.0 }
fn geometric_sequence(a: f64, r: f64, n: usize) -> Vec<f64> {
    (0..n).map(|i| a * r.powi(i as i32)).collect()
}
fn geometric_sum(a: f64, r: f64, n: usize) -> f64 { a * (1.0 - r.powi(n as i32)) / (1.0 - r) }
fn fibonacci_sequence(n: usize) -> Vec<u64> {
    let mut fib = Vec::with_capacity(n);
    if n >= 1 { fib.push(0); }
    if n >= 2 { fib.push(1); }
    for i in 2..n { fib.push(fib[i-1] + fib[i-2]); }
    fib
}

// Utility functions
fn count_digits(mut n: i32) -> usize {
    if n == 0 { return 1; }
    let mut count = 0;
    while n != 0 { count += 1; n /= 10; }
    count
}
fn reverse_number(mut n: i32) -> i32 {
    let mut reversed = 0;
    while n != 0 { reversed = reversed * 10 + n % 10; n /= 10; }
    reversed
}
fn is_palindrome(n: i32) -> bool { n == reverse_number(n) }
fn to_binary(mut n: i32) -> String {
    if n == 0 { return "0".to_string(); }
    let mut binary = String::new();
    while n > 0 { binary.insert(0, if n % 2 == 0 { '0' } else { '1' }); n /= 2; }
    binary
}
fn to_hexadecimal(mut n: i32) -> String {
    if n == 0 { return "0".to_string(); }
    let hex_chars = "0123456789ABCDEF";
    let mut hex = String::new();
    while n > 0 { hex.insert(0, hex_chars.chars().nth((n % 16) as usize).unwrap()); n /= 16; }
    hex
}
fn string_length(s: &str) -> usize { s.len() }
fn to_uppercase(s: &str) -> String { s.to_uppercase() }
fn to_lowercase(s: &str) -> String { s.to_lowercase() }
fn reverse_string(s: &str) -> String { s.chars().rev().collect() }

// ============================================================================
// EXPECTED OUTPUT:
// === Function Library Demo ===
// This program demonstrates various mathematical functions
//
// === Function Library Menu ===
// 1. Basic Mathematics
// 2. Trigonometry
// 3. Statistics
// 4. Number Theory
// 5. Geometry
// 6. Series and Sequences
// 7. Utility Functions
// 8. Exit
// Enter your choice (1-8): 1
//
// === Basic Mathematics ===
// a = 15, b = 7
// Addition: 15 + 7 = 22
// Subtraction: 15 - 7 = 8
// Multiplication: 15 * 7 = 105
// Division: 15 / 7 = 2.14
// Power: 15 ^ 7 = 170859375.00
// Square root of 15: 3.87
// Absolute value of -15: 15
// Floor of 15.7: 15
// Ceiling of 15.3: 16
// Round 15.5: 16
//
// === Function Library Menu ===
// 1. Basic Mathematics
// 2. Trigonometry
// 3. Statistics
// 4. Number Theory
// 5. Geometry
// 6. Series and Sequences
// 7. Utility Functions
// 8. Exit
// Enter your choice (1-8): 8
// Thank you for using Function Library!
// ============================================================================ 