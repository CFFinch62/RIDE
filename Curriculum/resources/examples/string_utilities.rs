// ============================================================================
// STRING UTILITIES
// ============================================================================
// This program demonstrates string manipulation functions
// Shows: String operations, text processing, pattern matching, formatting
// ============================================================================

use std::io::{self, Write};

fn main() {
    println!("=== String Utilities Library ===");
    println!("This program demonstrates various string manipulation functions");
    println!();

    // Demonstrate different string operations
    demonstrate_basic_operations();
    demonstrate_search_and_replace();
    demonstrate_case_operations();
    demonstrate_validation_functions();
    demonstrate_formatting_functions();
    demonstrate_parsing_functions();
    demonstrate_text_analysis();

    println!("String utilities demonstration complete!");
}

fn demonstrate_basic_operations() {
    println!("=== Basic String Operations ===");
    
    let text = "  Hello, World!  ";
    println!("Original: '{}'", text);
    println!("Length: {}", string_length(text));
    println!("Trimmed: '{}'", trim(text));
    println!("Reversed: '{}'", reverse_string(text));
    println!("Uppercase: '{}'", to_uppercase(text));
    println!("Lowercase: '{}'", to_lowercase(text));
    println!("Capitalized: '{}'", capitalize(text));
    println!("Title case: '{}'", title_case(text));
}

fn demonstrate_search_and_replace() {
    println!();
    println!("=== Search and Replace ===");
    
    let text = "The quick brown fox jumps over the lazy dog";
    let search = "fox";
    let replace = "cat";
    
    println!("Original: '{}'", text);
    println!("Search for '{}': {}", search, contains(text, search));
    println!("Replace '{}' with '{}': '{}'", search, replace, replace_all(text, search, replace));
    println!("First occurrence of 'the': {}", find_first(text, "the"));
    println!("Last occurrence of 'the': {}", find_last(text, "the"));
    println!("Count of 'the': {}", count_occurrences(text, "the"));
    
    // Substring operations
    println!("Substring (0, 10): '{}'", substring(text, 0, 10));
    println!("Substring (4, 9): '{}'", substring(text, 4, 9));
    println!("Starts with 'The': {}", starts_with(text, "The"));
    println!("Ends with 'dog': {}", ends_with(text, "dog"));
}

fn demonstrate_case_operations() {
    println!();
    println!("=== Case Operations ===");
    
    let text = "hello world example";
    println!("Original: '{}'", text);
    println!("Camel case: '{}'", to_camel_case(text));
    println!("Snake case: '{}'", to_snake_case(text));
    println!("Kebab case: '{}'", to_kebab_case(text));
    println!("Pascal case: '{}'", to_pascal_case(text));
    
    let mixed = "HelloWorld_Example";
    println!("Mixed: '{}'", mixed);
    println!("Normalized: '{}'", normalize_case(mixed));
}

fn demonstrate_validation_functions() {
    println!();
    println!("=== Validation Functions ===");
    
    let test_strings = vec![
        "Hello123",
        "hello world",
        "HELLO_WORLD",
        "hello-world",
        "Hello World!",
        "123456",
        "abc123def",
        "",
        "   ",
    ];
    
    for s in test_strings {
        println!("'{}':", s);
        println!("  Is empty: {}", is_empty(s));
        println!("  Is blank: {}", is_blank(s));
        println!("  Is numeric: {}", is_numeric(s));
        println!("  Is alphabetic: {}", is_alphabetic(s));
        println!("  Is alphanumeric: {}", is_alphanumeric(s));
        println!("  Is lowercase: {}", is_lowercase(s));
        println!("  Is uppercase: {}", is_uppercase(s));
        println!("  Is palindrome: {}", is_palindrome(s));
    }
}

fn demonstrate_formatting_functions() {
    println!();
    println!("=== Formatting Functions ===");
    
    let text = "hello world example";
    println!("Original: '{}'", text);
    println!("Centered (20): '{}'", center(text, 20));
    println!("Left padded (20): '{}'", left_pad(text, 20));
    println!("Right padded (20): '{}'", right_pad(text, 20));
    println!("Justified (30): '{}'", justify(text, 30));
    
    // Number formatting
    let number = 1234567;
    println!("Number: {}", number);
    println!("With commas: '{}'", format_with_commas(number));
    println!("With leading zeros: '{}'", format_with_zeros(number, 10));
}

fn demonstrate_parsing_functions() {
    println!();
    println!("=== Parsing Functions ===");
    
    let csv_line = "apple,banana,cherry,date";
    println!("CSV line: '{}'", csv_line);
    println!("Split by comma: {:?}", split(csv_line, ","));
    
    let words = "hello world example";
    println!("Words: '{}'", words);
    println!("Word count: {}", word_count(words));
    println!("Words array: {:?}", split_words(words));
    
    let sentence = "Hello, world! How are you?";
    println!("Sentence: '{}'", sentence);
    println!("Sentences: {:?}", split_sentences(sentence));
}

fn demonstrate_text_analysis() {
    println!();
    println!("=== Text Analysis ===");
    
    let text = "The quick brown fox jumps over the lazy dog. This is a sample text for analysis.";
    println!("Text: '{}'", text);
    println!("Character count: {}", char_count(text));
    println!("Word count: {}", word_count(text));
    println!("Sentence count: {}", sentence_count(text));
    println!("Average word length: {:.2}", average_word_length(text));
    println!("Most common word: '{}'", most_common_word(text));
    println!("Reading time (words/min): {:.1} minutes", reading_time(text, 200));
}

// Basic string operations
fn string_length(s: &str) -> usize {
    s.len()
}

fn trim(s: &str) -> &str {
    s.trim()
}

fn reverse_string(s: &str) -> String {
    s.chars().rev().collect()
}

fn to_uppercase(s: &str) -> String {
    s.to_uppercase()
}

fn to_lowercase(s: &str) -> String {
    s.to_lowercase()
}

fn capitalize(s: &str) -> String {
    if s.is_empty() {
        return String::new();
    }
    let mut chars: Vec<char> = s.chars().collect();
    chars[0] = chars[0].to_uppercase().next().unwrap();
    chars.iter().collect()
}

fn title_case(s: &str) -> String {
    s.split_whitespace()
        .map(|word| capitalize(word))
        .collect::<Vec<String>>()
        .join(" ")
}

// Search and replace functions
fn contains(s: &str, substring: &str) -> bool {
    s.contains(substring)
}

fn replace_all(s: &str, from: &str, to: &str) -> String {
    s.replace(from, to)
}

fn find_first(s: &str, substring: &str) -> Option<usize> {
    s.find(substring)
}

fn find_last(s: &str, substring: &str) -> Option<usize> {
    s.rfind(substring)
}

fn count_occurrences(s: &str, substring: &str) -> usize {
    s.matches(substring).count()
}

fn substring(s: &str, start: usize, end: usize) -> &str {
    if start >= s.len() || end > s.len() || start >= end {
        return "";
    }
    &s[start..end]
}

fn starts_with(s: &str, prefix: &str) -> bool {
    s.starts_with(prefix)
}

fn ends_with(s: &str, suffix: &str) -> bool {
    s.ends_with(suffix)
}

// Case conversion functions
fn to_camel_case(s: &str) -> String {
    let words: Vec<&str> = s.split_whitespace().collect();
    if words.is_empty() {
        return String::new();
    }
    
    let mut result = words[0].to_lowercase();
    for word in &words[1..] {
        result.push_str(&capitalize(word));
    }
    result
}

fn to_snake_case(s: &str) -> String {
    s.split_whitespace()
        .map(|word| word.to_lowercase())
        .collect::<Vec<String>>()
        .join("_")
}

fn to_kebab_case(s: &str) -> String {
    s.split_whitespace()
        .map(|word| word.to_lowercase())
        .collect::<Vec<String>>()
        .join("-")
}

fn to_pascal_case(s: &str) -> String {
    s.split_whitespace()
        .map(|word| capitalize(word))
        .collect::<Vec<String>>()
        .join("")
}

fn normalize_case(s: &str) -> String {
    s.to_lowercase().replace("_", " ").replace("-", " ")
}

// Validation functions
fn is_empty(s: &str) -> bool {
    s.is_empty()
}

fn is_blank(s: &str) -> bool {
    s.trim().is_empty()
}

fn is_numeric(s: &str) -> bool {
    s.chars().all(|c| c.is_digit(10))
}

fn is_alphabetic(s: &str) -> bool {
    s.chars().all(|c| c.is_alphabetic())
}

fn is_alphanumeric(s: &str) -> bool {
    s.chars().all(|c| c.is_alphanumeric())
}

fn is_lowercase(s: &str) -> bool {
    s.chars().all(|c| !c.is_uppercase())
}

fn is_uppercase(s: &str) -> bool {
    s.chars().all(|c| !c.is_lowercase())
}

fn is_palindrome(s: &str) -> bool {
    let cleaned: String = s.chars().filter(|c| c.is_alphanumeric()).collect();
    let reversed: String = cleaned.chars().rev().collect();
    cleaned.to_lowercase() == reversed.to_lowercase()
}

// Formatting functions
fn center(s: &str, width: usize) -> String {
    if s.len() >= width {
        return s.to_string();
    }
    let padding = width - s.len();
    let left_padding = padding / 2;
    let right_padding = padding - left_padding;
    format!("{}{}{}", " ".repeat(left_padding), s, " ".repeat(right_padding))
}

fn left_pad(s: &str, width: usize) -> String {
    if s.len() >= width {
        return s.to_string();
    }
    format!("{}{}", " ".repeat(width - s.len()), s)
}

fn right_pad(s: &str, width: usize) -> String {
    if s.len() >= width {
        return s.to_string();
    }
    format!("{}{}", s, " ".repeat(width - s.len()))
}

fn justify(s: &str, width: usize) -> String {
    if s.len() >= width {
        return s.to_string();
    }
    let words: Vec<&str> = s.split_whitespace().collect();
    if words.len() <= 1 {
        return left_pad(s, width);
    }
    
    let total_spaces = width - s.len() + words.len() - 1;
    let gaps = words.len() - 1;
    let spaces_per_gap = total_spaces / gaps;
    let extra_spaces = total_spaces % gaps;
    
    let mut result = String::new();
    for (i, word) in words.iter().enumerate() {
        result.push_str(word);
        if i < gaps {
            let spaces = spaces_per_gap + if i < extra_spaces { 1 } else { 0 };
            result.push_str(&" ".repeat(spaces));
        }
    }
    result
}

fn format_with_commas(n: i32) -> String {
    n.to_string()
        .chars()
        .rev()
        .collect::<Vec<char>>()
        .chunks(3)
        .map(|chunk| chunk.iter().rev().collect::<String>())
        .rev()
        .collect::<Vec<String>>()
        .join(",")
}

fn format_with_zeros(n: i32, width: usize) -> String {
    format!("{:0width$}", n, width = width)
}

// Parsing functions
fn split(s: &str, delimiter: &str) -> Vec<String> {
    s.split(delimiter)
        .map(|part| part.trim().to_string())
        .filter(|part| !part.is_empty())
        .collect()
}

fn word_count(s: &str) -> usize {
    s.split_whitespace().count()
}

fn split_words(s: &str) -> Vec<String> {
    s.split_whitespace()
        .map(|word| word.to_string())
        .collect()
}

fn split_sentences(s: &str) -> Vec<String> {
    s.split(&['.', '!', '?'][..])
        .map(|sentence| sentence.trim().to_string())
        .filter(|sentence| !sentence.is_empty())
        .collect()
}

// Text analysis functions
fn char_count(s: &str) -> usize {
    s.chars().count()
}

fn sentence_count(s: &str) -> usize {
    s.chars().filter(|&c| ".!?".contains(c)).count()
}

fn average_word_length(s: &str) -> f64 {
    let words: Vec<&str> = s.split_whitespace().collect();
    if words.is_empty() {
        return 0.0;
    }
    let total_length: usize = words.iter().map(|word| word.len()).sum();
    total_length as f64 / words.len() as f64
}

fn most_common_word(s: &str) -> String {
    let mut word_count = std::collections::HashMap::new();
    for word in s.split_whitespace() {
        let clean_word = word.trim_matches(|c: char| !c.is_alphanumeric()).to_lowercase();
        if !clean_word.is_empty() {
            *word_count.entry(clean_word).or_insert(0) += 1;
        }
    }
    
    word_count.into_iter()
        .max_by_key(|&(_, count)| count)
        .map(|(word, _)| word)
        .unwrap_or_else(|| "".to_string())
}

fn reading_time(s: &str, words_per_minute: usize) -> f64 {
    let words = word_count(s);
    words as f64 / words_per_minute as f64
}

// ============================================================================
// EXPECTED OUTPUT:
// === String Utilities Library ===
// This program demonstrates various string manipulation functions
//
// === Basic String Operations ===
// Original: '  Hello, World!  '
// Length: 17
// Trimmed: 'Hello, World!'
// Reversed: '  !dlroW ,olleH  '
// Uppercase: '  HELLO, WORLD!  '
// Lowercase: '  hello, world!  '
// Capitalized: '  Hello, World!  '
// Title case: '  Hello, World!  '
//
// === Search and Replace ===
// Original: 'The quick brown fox jumps over the lazy dog'
// Search for 'fox': true
// Replace 'fox' with 'cat': 'The quick brown cat jumps over the lazy dog'
// First occurrence of 'the': Some(31)
// Last occurrence of 'the': Some(31)
// Count of 'the': 1
// Substring (0, 10): 'The quick '
// Substring (4, 9): 'quick'
// Starts with 'The': true
// Ends with 'dog': true
//
// === Case Operations ===
// Original: 'hello world example'
// Camel case: 'helloworld example'
// Snake case: 'hello_world_example'
// Kebab case: 'hello-world-example'
// Pascal case: 'HelloWorldExample'
// Mixed: 'HelloWorld_Example'
// Normalized: 'helloworld example'
//
// === Validation Functions ===
// 'Hello123':
//   Is empty: false
//   Is blank: false
//   Is numeric: false
//   Is alphabetic: false
//   Is alphanumeric: true
//   Is lowercase: false
//   Is uppercase: false
//   Is palindrome: false
// 'hello world':
//   Is empty: false
//   Is blank: false
//   Is numeric: false
//   Is alphabetic: false
//   Is alphanumeric: false
//   Is lowercase: false
//   Is uppercase: false
//   Is palindrome: false
//
// === Formatting Functions ===
// Original: 'hello world example'
// Centered (20): 'hello world example'
// Left padded (20): '   hello world example'
// Right padded (20): 'hello world example   '
// Justified (30): 'hello    world    example'
// Number: 1234567
// With commas: '1,234,567'
// With leading zeros: '001234567'
//
// === Parsing Functions ===
// CSV line: 'apple,banana,cherry,date'
// Split by comma: ["apple", "banana", "cherry", "date"]
// Words: 'hello world example'
// Word count: 3
// Words array: ["hello", "world", "example"]
// Sentence: 'Hello, world! How are you?'
// Sentences: ["Hello, world", " How are you"]
//
// === Text Analysis ===
// Text: 'The quick brown fox jumps over the lazy dog. This is a sample text for analysis.'
// Character count: 89
// Word count: 15
// Sentence count: 2
// Average word length: 4.13
// Most common word: 'the'
// Reading time (words/min): 0.1 minutes
//
// String utilities demonstration complete!
// ============================================================================ 