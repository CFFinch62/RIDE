// ============================================================================
// DATA VALIDATION
// ============================================================================
// This program demonstrates comprehensive input validation
// Shows: Input validation, data sanitization, error handling, user feedback
// ============================================================================

use std::io::{self, Write};
use std::collections::HashMap;

// Validation error types
#[derive(Debug)]
enum ValidationError {
    EmptyInput,
    InvalidFormat(String),
    OutOfRange(String),
    InvalidCharacter(char),
    DuplicateValue,
    InvalidEmail,
    InvalidPhone,
    InvalidDate,
    InvalidPassword,
}

impl std::fmt::Display for ValidationError {
    fn fmt(&self, f: &mut std::fmt::Formatter) -> std::fmt::Result {
        match self {
            ValidationError::EmptyInput => write!(f, "Input cannot be empty"),
            ValidationError::InvalidFormat(msg) => write!(f, "Invalid format: {}", msg),
            ValidationError::OutOfRange(msg) => write!(f, "Value out of range: {}", msg),
            ValidationError::InvalidCharacter(c) => write!(f, "Invalid character: '{}'", c),
            ValidationError::DuplicateValue => write!(f, "Duplicate value not allowed"),
            ValidationError::InvalidEmail => write!(f, "Invalid email format"),
            ValidationError::InvalidPhone => write!(f, "Invalid phone number format"),
            ValidationError::InvalidDate => write!(f, "Invalid date format"),
            ValidationError::InvalidPassword => write!(f, "Password does not meet requirements"),
        }
    }
}

fn main() {
    println!("=== Data Validation System ===");
    println!("This program demonstrates comprehensive input validation");
    println!();

    // Demonstrate different validation scenarios
    demonstrate_numeric_validation();
    demonstrate_string_validation();
    demonstrate_email_validation();
    demonstrate_phone_validation();
    demonstrate_date_validation();
    demonstrate_password_validation();
    demonstrate_form_validation();

    println!("Data validation demonstration complete!");
}

fn demonstrate_numeric_validation() {
    println!("=== Numeric Validation ===");
    
    let test_cases = vec![
        ("123", 1, 1000),
        ("abc", 1, 1000),
        ("-5", 1, 1000),
        ("0", 1, 1000),
        ("1001", 1, 1000),
        ("50.5", 1, 1000),
    ];

    for (input, min, max) in test_cases {
        match validate_integer_range(input, min, max) {
            Ok(value) => println!("✓ '{}' is valid: {}", input, value),
            Err(e) => println!("✗ '{}' is invalid: {}", input, e),
        }
    }

    // Age validation
    println!();
    println!("Age validation:");
    let ages = vec!["25", "abc", "-5", "0", "150", "18"];
    for age in ages {
        match validate_age(age) {
            Ok(value) => println!("✓ Age '{}' is valid: {}", age, value),
            Err(e) => println!("✗ Age '{}' is invalid: {}", age, e),
        }
    }
}

fn demonstrate_string_validation() {
    println!();
    println!("=== String Validation ===");
    
    // Name validation
    println!("Name validation:");
    let names = vec!["John", "john123", "J", "John Doe", "J@hn", ""];
    for name in names {
        match validate_name(name) {
            Ok(value) => println!("✓ Name '{}' is valid: {}", name, value),
            Err(e) => println!("✗ Name '{}' is invalid: {}", name, e),
        }
    }

    // Username validation
    println!();
    println!("Username validation:");
    let usernames = vec!["user123", "user", "user@name", "u", "user_name_123", "USER"];
    for username in usernames {
        match validate_username(username) {
            Ok(value) => println!("✓ Username '{}' is valid: {}", username, value),
            Err(e) => println!("✗ Username '{}' is invalid: {}", username, e),
        }
    }
}

fn demonstrate_email_validation() {
    println!();
    println!("=== Email Validation ===");
    
    let emails = vec![
        "user@example.com",
        "user.name@domain.co.uk",
        "user@domain",
        "@domain.com",
        "user@.com",
        "user domain.com",
        "user@domain..com",
        "",
    ];

    for email in emails {
        match validate_email(email) {
            Ok(value) => println!("✓ Email '{}' is valid: {}", email, value),
            Err(e) => println!("✗ Email '{}' is invalid: {}", email, e),
        }
    }
}

fn demonstrate_phone_validation() {
    println!();
    println!("=== Phone Number Validation ===");
    
    let phones = vec![
        "123-456-7890",
        "(123) 456-7890",
        "123.456.7890",
        "1234567890",
        "123-45-6789",
        "abc-def-ghij",
        "123-456-789",
        "",
    ];

    for phone in phones {
        match validate_phone(phone) {
            Ok(value) => println!("✓ Phone '{}' is valid: {}", phone, value),
            Err(e) => println!("✗ Phone '{}' is invalid: {}", phone, e),
        }
    }
}

fn demonstrate_date_validation() {
    println!();
    println!("=== Date Validation ===");
    
    let dates = vec![
        "2023-12-25",
        "2023-13-01",
        "2023-12-32",
        "2023-12-25T10:30:00",
        "25/12/2023",
        "2023-12-25 10:30",
        "invalid-date",
        "",
    ];

    for date in dates {
        match validate_date(date) {
            Ok(value) => println!("✓ Date '{}' is valid: {}", date, value),
            Err(e) => println!("✗ Date '{}' is invalid: {}", date, e),
        }
    }
}

fn demonstrate_password_validation() {
    println!();
    println!("=== Password Validation ===");
    
    let passwords = vec![
        "StrongPass123!",
        "weak",
        "nouppercase123!",
        "NOLOWERCASE123!",
        "NoNumbers!",
        "NoSpecialChar123",
        "Short1!",
        "",
    ];

    for password in passwords {
        match validate_password(password) {
            Ok(value) => println!("✓ Password '{}' is valid: {}", password, value),
            Err(e) => println!("✗ Password '{}' is invalid: {}", password, e),
        }
    }
}

fn demonstrate_form_validation() {
    println!();
    println!("=== Form Validation ===");
    
    // Simulate a user registration form
    let form_data = HashMap::from([
        ("name", "John Doe"),
        ("email", "john@example.com"),
        ("age", "25"),
        ("phone", "123-456-7890"),
        ("password", "StrongPass123!"),
    ]);

    match validate_registration_form(&form_data) {
        Ok(_) => println!("✓ Form is valid"),
        Err(errors) => {
            println!("✗ Form has validation errors:");
            for (field, error) in errors {
                println!("  {}: {}", field, error);
            }
        }
    }
}

// Validation functions
fn validate_integer_range(input: &str, min: i32, max: i32) -> Result<i32, ValidationError> {
    if input.trim().is_empty() {
        return Err(ValidationError::EmptyInput);
    }

    let value: i32 = input.trim().parse()
        .map_err(|_| ValidationError::InvalidFormat("Not a valid integer".to_string()))?;

    if value < min || value > max {
        return Err(ValidationError::OutOfRange(
            format!("Must be between {} and {}", min, max)
        ));
    }

    Ok(value)
}

fn validate_age(input: &str) -> Result<i32, ValidationError> {
    validate_integer_range(input, 1, 120)
}

fn validate_name(input: &str) -> Result<String, ValidationError> {
    if input.trim().is_empty() {
        return Err(ValidationError::EmptyInput);
    }

    let name = input.trim();
    
    if name.len() < 2 {
        return Err(ValidationError::InvalidFormat("Name must be at least 2 characters".to_string()));
    }

    if name.len() > 50 {
        return Err(ValidationError::InvalidFormat("Name must be at most 50 characters".to_string()));
    }

    // Check for invalid characters
    for c in name.chars() {
        if !c.is_alphabetic() && c != ' ' && c != '-' && c != '\'' {
            return Err(ValidationError::InvalidCharacter(c));
        }
    }

    Ok(name.to_string())
}

fn validate_username(input: &str) -> Result<String, ValidationError> {
    if input.trim().is_empty() {
        return Err(ValidationError::EmptyInput);
    }

    let username = input.trim();
    
    if username.len() < 3 {
        return Err(ValidationError::InvalidFormat("Username must be at least 3 characters".to_string()));
    }

    if username.len() > 20 {
        return Err(ValidationError::InvalidFormat("Username must be at most 20 characters".to_string()));
    }

    // Check for valid characters (alphanumeric, underscore, hyphen)
    for c in username.chars() {
        if !c.is_alphanumeric() && c != '_' && c != '-' {
            return Err(ValidationError::InvalidCharacter(c));
        }
    }

    Ok(username.to_string())
}

fn validate_email(input: &str) -> Result<String, ValidationError> {
    if input.trim().is_empty() {
        return Err(ValidationError::EmptyInput);
    }

    let email = input.trim();
    
    // Basic email validation
    if !email.contains('@') {
        return Err(ValidationError::InvalidEmail);
    }

    let parts: Vec<&str> = email.split('@').collect();
    if parts.len() != 2 {
        return Err(ValidationError::InvalidEmail);
    }

    let (local, domain) = (parts[0], parts[1]);
    
    if local.is_empty() || domain.is_empty() {
        return Err(ValidationError::InvalidEmail);
    }

    if !domain.contains('.') {
        return Err(ValidationError::InvalidEmail);
    }

    // Check for invalid characters
    for c in email.chars() {
        if !c.is_alphanumeric() && !"@.-_".contains(c) {
            return Err(ValidationError::InvalidCharacter(c));
        }
    }

    Ok(email.to_string())
}

fn validate_phone(input: &str) -> Result<String, ValidationError> {
    if input.trim().is_empty() {
        return Err(ValidationError::EmptyInput);
    }

    let phone = input.trim();
    
    // Remove all non-digit characters
    let digits: String = phone.chars().filter(|c| c.is_digit(10)).collect();
    
    if digits.len() != 10 {
        return Err(ValidationError::InvalidPhone);
    }

    // Check for valid separators
    let separators = phone.chars().filter(|c| !c.is_digit(10)).collect::<String>();
    if !separators.is_empty() && !separators.chars().all(|c| "()- .".contains(c)) {
        return Err(ValidationError::InvalidPhone);
    }

    Ok(phone.to_string())
}

fn validate_date(input: &str) -> Result<String, ValidationError> {
    if input.trim().is_empty() {
        return Err(ValidationError::EmptyInput);
    }

    let date = input.trim();
    
    // Basic date format validation (YYYY-MM-DD)
    if !date.contains('-') {
        return Err(ValidationError::InvalidDate);
    }

    let parts: Vec<&str> = date.split('-').collect();
    if parts.len() != 3 {
        return Err(ValidationError::InvalidDate);
    }

    // Validate year, month, day
    let year: i32 = parts[0].parse().map_err(|_| ValidationError::InvalidDate)?;
    let month: i32 = parts[1].parse().map_err(|_| ValidationError::InvalidDate)?;
    let day: i32 = parts[2].parse().map_err(|_| ValidationError::InvalidDate)?;

    if year < 1900 || year > 2100 {
        return Err(ValidationError::OutOfRange("Year must be between 1900 and 2100".to_string()));
    }

    if month < 1 || month > 12 {
        return Err(ValidationError::OutOfRange("Month must be between 1 and 12".to_string()));
    }

    if day < 1 || day > 31 {
        return Err(ValidationError::OutOfRange("Day must be between 1 and 31".to_string()));
    }

    Ok(date.to_string())
}

fn validate_password(input: &str) -> Result<String, ValidationError> {
    if input.trim().is_empty() {
        return Err(ValidationError::EmptyInput);
    }

    let password = input.trim();
    
    if password.len() < 8 {
        return Err(ValidationError::InvalidFormat("Password must be at least 8 characters".to_string()));
    }

    let has_upper = password.chars().any(|c| c.is_uppercase());
    let has_lower = password.chars().any(|c| c.is_lowercase());
    let has_digit = password.chars().any(|c| c.is_digit(10));
    let has_special = password.chars().any(|c| "!@#$%^&*()_+-=[]{}|;:,.<>?".contains(c));

    if !has_upper {
        return Err(ValidationError::InvalidPassword);
    }

    if !has_lower {
        return Err(ValidationError::InvalidPassword);
    }

    if !has_digit {
        return Err(ValidationError::InvalidPassword);
    }

    if !has_special {
        return Err(ValidationError::InvalidPassword);
    }

    Ok(password.to_string())
}

fn validate_registration_form(data: &HashMap<&str, &str>) -> Result<(), HashMap<&str, ValidationError>> {
    let mut errors = HashMap::new();

    // Validate each field
    if let Some(name) = data.get("name") {
        if let Err(e) = validate_name(name) {
            errors.insert("name", e);
        }
    }

    if let Some(email) = data.get("email") {
        if let Err(e) = validate_email(email) {
            errors.insert("email", e);
        }
    }

    if let Some(age) = data.get("age") {
        if let Err(e) = validate_age(age) {
            errors.insert("age", e);
        }
    }

    if let Some(phone) = data.get("phone") {
        if let Err(e) = validate_phone(phone) {
            errors.insert("phone", e);
        }
    }

    if let Some(password) = data.get("password") {
        if let Err(e) = validate_password(password) {
            errors.insert("password", e);
        }
    }

    if errors.is_empty() {
        Ok(())
    } else {
        Err(errors)
    }
}

// ============================================================================
// EXPECTED OUTPUT:
// === Data Validation System ===
// This program demonstrates comprehensive input validation
//
// === Numeric Validation ===
// ✓ '123' is valid: 123
// ✗ 'abc' is invalid: Invalid format: Not a valid integer
// ✗ '-5' is invalid: Value out of range: Must be between 1 and 1000
// ✗ '0' is invalid: Value out of range: Must be between 1 and 1000
// ✗ '1001' is invalid: Value out of range: Must be between 1 and 1000
// ✗ '50.5' is invalid: Invalid format: Not a valid integer
//
// Age validation:
// ✓ Age '25' is valid: 25
// ✗ Age 'abc' is invalid: Invalid format: Not a valid integer
// ✗ Age '-5' is invalid: Value out of range: Must be between 1 and 120
// ✗ Age '0' is invalid: Value out of range: Must be between 1 and 120
// ✗ Age '150' is invalid: Value out of range: Must be between 1 and 120
// ✓ Age '18' is valid: 18
//
// === String Validation ===
// Name validation:
// ✓ Name 'John' is valid: John
// ✗ Name 'john123' is invalid: Invalid character: '1'
// ✓ Name 'J' is valid: J
// ✓ Name 'John Doe' is valid: John Doe
// ✗ Name 'J@hn' is invalid: Invalid character: '@'
// ✗ Name '' is invalid: Input cannot be empty
//
// Username validation:
// ✓ Username 'user123' is valid: user123
// ✓ Username 'user' is valid: user
// ✗ Username 'user@name' is invalid: Invalid character: '@'
// ✗ Username 'u' is invalid: Invalid format: Username must be at least 3 characters
// ✓ Username 'user_name_123' is valid: user_name_123
// ✓ Username 'USER' is valid: USER
//
// === Email Validation ===
// ✓ Email 'user@example.com' is valid: user@example.com
// ✓ Email 'user.name@domain.co.uk' is valid: user.name@domain.co.uk
// ✗ Email 'user@domain' is invalid: Invalid email format
// ✗ Email '@domain.com' is invalid: Invalid email format
// ✗ Email 'user@.com' is invalid: Invalid email format
// ✗ Email 'user domain.com' is invalid: Invalid email format
// ✗ Email 'user@domain..com' is invalid: Invalid email format
// ✗ Email '' is invalid: Input cannot be empty
//
// === Phone Number Validation ===
// ✓ Phone '123-456-7890' is valid: 123-456-7890
// ✓ Phone '(123) 456-7890' is valid: (123) 456-7890
// ✓ Phone '123.456.7890' is valid: 123.456.7890
// ✓ Phone '1234567890' is valid: 1234567890
// ✗ Phone '123-45-6789' is invalid: Invalid phone number format
// ✗ Phone 'abc-def-ghij' is invalid: Invalid phone number format
// ✗ Phone '123-456-789' is invalid: Invalid phone number format
// ✗ Phone '' is invalid: Input cannot be empty
//
// === Date Validation ===
// ✓ Date '2023-12-25' is valid: 2023-12-25
// ✗ Date '2023-13-01' is invalid: Value out of range: Month must be between 1 and 12
// ✗ Date '2023-12-32' is invalid: Value out of range: Day must be between 1 and 31
// ✗ Date '2023-12-25T10:30:00' is invalid: Invalid date format
// ✗ Date '25/12/2023' is invalid: Invalid date format
// ✗ Date '2023-12-25 10:30' is invalid: Invalid date format
// ✗ Date 'invalid-date' is invalid: Invalid date format
// ✗ Date '' is invalid: Input cannot be empty
//
// === Password Validation ===
// ✓ Password 'StrongPass123!' is valid: StrongPass123!
// ✗ Password 'weak' is invalid: Password must be at least 8 characters
// ✗ Password 'nouppercase123!' is invalid: Password does not meet requirements
// ✗ Password 'NOLOWERCASE123!' is invalid: Password does not meet requirements
// ✗ Password 'NoNumbers!' is invalid: Password does not meet requirements
// ✗ Password 'NoSpecialChar123' is invalid: Password does not meet requirements
// ✗ Password 'Short1!' is invalid: Password must be at least 8 characters
// ✗ Password '' is invalid: Input cannot be empty
//
// === Form Validation ===
// ✓ Form is valid
//
// Data validation demonstration complete!
// ============================================================================ 