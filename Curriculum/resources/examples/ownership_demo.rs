// ============================================================================
// OWNERSHIP DEMO
// ============================================================================
// This program demonstrates Rust ownership concepts
// Shows: Ownership, borrowing, references, move semantics, lifetimes
// ============================================================================

fn main() {
    println!("=== Rust Ownership Demonstration ===");
    println!();

    // 1. Basic Ownership
    println!("1. Basic Ownership:");
    let s1 = String::from("hello");
    println!("s1 = '{}'", s1);
    
    // s1 is moved to s2
    let s2 = s1;
    println!("s2 = '{}'", s2);
    // println!("s1 = '{}'", s1); // This would cause a compile error!
    
    // s2 is moved to s3
    let s3 = s2;
    println!("s3 = '{}'", s3);
    println!();

    // 2. Borrowing (References)
    println!("2. Borrowing (References):");
    let s4 = String::from("world");
    println!("s4 = '{}'", s4);
    
    // Immutable borrow
    let len = calculate_length(&s4);
    println!("Length of '{}' is {}", s4, len);
    
    // Multiple immutable borrows
    let r1 = &s4;
    let r2 = &s4;
    println!("r1 = '{}', r2 = '{}'", r1, r2);
    println!();

    // 3. Mutable Borrowing
    println!("3. Mutable Borrowing:");
    let mut s5 = String::from("hello");
    println!("Before: s5 = '{}'", s5);
    
    change_string(&mut s5);
    println!("After: s5 = '{}'", s5);
    println!();

    // 4. Ownership with Vectors
    println!("4. Ownership with Vectors:");
    let mut v1 = vec![1, 2, 3, 4, 5];
    println!("v1 = {:?}", v1);
    
    // Move ownership
    let v2 = v1;
    println!("v2 = {:?}", v2);
    // println!("v1 = {:?}", v1); // This would cause a compile error!
    
    // Borrow for reading
    let sum = calculate_sum(&v2);
    println!("Sum of v2 = {}", sum);
    println!("v2 = {:?}", v2); // Still accessible
    
    // Mutable borrow for modification
    let mut v3 = vec![10, 20, 30];
    println!("Before: v3 = {:?}", v3);
    double_vector(&mut v3);
    println!("After: v3 = {:?}", v3);
    println!();

    // 5. Ownership Rules Demonstration
    println!("5. Ownership Rules:");
    
    // Rule 1: Each value has a variable that's called its "owner"
    let x = 5;
    println!("x owns the value: {}", x);
    
    // Rule 2: There can only be one owner at a time
    let y = x; // x's value is copied to y (because i32 implements Copy)
    println!("y owns the value: {}", y);
    println!("x still owns the value: {}", x); // Works because i32 is Copy
    
    // Rule 3: When the owner goes out of scope, the value will be dropped
    {
        let z = String::from("temporary");
        println!("z = '{}' (in scope)", z);
    } // z goes out of scope here, String is dropped
    println!("z is now out of scope and dropped");
    println!();

    // 6. Clone vs Copy
    println!("6. Clone vs Copy:");
    
    // Copy trait (for simple types)
    let a = 42;
    let b = a; // Copy
    println!("a = {}, b = {}", a, b);
    
    // Clone trait (for complex types)
    let s6 = String::from("hello");
    let s7 = s6.clone(); // Clone
    println!("s6 = '{}', s7 = '{}'", s6, s7);
    println!();

    // 7. Function Ownership
    println!("7. Function Ownership:");
    
    let s8 = String::from("function test");
    println!("Before function: s8 = '{}'", s8);
    
    takes_ownership(s8);
    // println!("After function: s8 = '{}'", s8); // s8 is no longer valid!
    
    let x2 = 5;
    println!("Before function: x2 = {}", x2);
    
    makes_copy(x2);
    println!("After function: x2 = {}", x2); // x2 is still valid (Copy trait)
    println!();

    // 8. Return Values and Ownership
    println!("8. Return Values and Ownership:");
    
    let s9 = gives_ownership();
    println!("s9 = '{}'", s9);
    
    let s10 = String::from("hello");
    let s11 = takes_and_gives_back(s10);
    println!("s11 = '{}'", s11);
    // s10 is no longer valid, s11 is now the owner
    println!();

    println!("Ownership demonstration complete!");
}

// Function that takes an immutable reference
fn calculate_length(s: &String) -> usize {
    s.len()
}

// Function that takes a mutable reference
fn change_string(s: &mut String) {
    s.push_str(" world");
}

// Function that takes an immutable reference to a vector
fn calculate_sum(v: &Vec<i32>) -> i32 {
    v.iter().sum()
}

// Function that takes a mutable reference to a vector
fn double_vector(v: &mut Vec<i32>) {
    for i in v.iter_mut() {
        *i *= 2;
    }
}

// Function that takes ownership
fn takes_ownership(some_string: String) {
    println!("takes_ownership: some_string = '{}'", some_string);
} // some_string goes out of scope and is dropped

// Function that makes a copy
fn makes_copy(some_integer: i32) {
    println!("makes_copy: some_integer = {}", some_integer);
} // some_integer goes out of scope, nothing special happens

// Function that gives ownership
fn gives_ownership() -> String {
    let some_string = String::from("yours");
    some_string // some_string is returned and moves out to the calling function
}

// Function that takes and gives back ownership
fn takes_and_gives_back(a_string: String) -> String {
    a_string // a_string is returned and moves out to the calling function
}

// ============================================================================
// EXPECTED OUTPUT:
// === Rust Ownership Demonstration ===
//
// 1. Basic Ownership:
// s1 = 'hello'
// s2 = 'hello'
// s3 = 'hello'
//
// 2. Borrowing (References):
// s4 = 'world'
// Length of 'world' is 5
// r1 = 'world', r2 = 'world'
//
// 3. Mutable Borrowing:
// Before: s5 = 'hello'
// After: s5 = 'hello world'
//
// 4. Ownership with Vectors:
// v1 = [1, 2, 3, 4, 5]
// v2 = [1, 2, 3, 4, 5]
// Sum of v2 = 15
// v2 = [1, 2, 3, 4, 5]
// Before: v3 = [10, 20, 30]
// After: v3 = [20, 40, 60]
//
// 5. Ownership Rules:
// x owns the value: 5
// y owns the value: 5
// x still owns the value: 5
// z = 'temporary' (in scope)
// z is now out of scope and dropped
//
// 6. Clone vs Copy:
// a = 42, b = 42
// s6 = 'hello', s7 = 'hello'
//
// 7. Function Ownership:
// Before function: s8 = 'function test'
// takes_ownership: some_string = 'function test'
// Before function: x2 = 5
// makes_copy: some_integer = 5
// After function: x2 = 5
//
// 8. Return Values and Ownership:
// s9 = 'yours'
// s11 = 'hello'
// Ownership demonstration complete!
// ============================================================================ 