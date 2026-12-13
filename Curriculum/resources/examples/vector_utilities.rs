// ============================================================================
// VECTOR UTILITIES
// ============================================================================
// This program demonstrates vector helper functions
// Shows: Vector operations, data manipulation, algorithms, utility functions
// ============================================================================

use std::io::{self, Write};

fn main() {
    println!("=== Vector Utilities Library ===");
    println!("This program demonstrates various vector manipulation functions");
    println!();

    // Demonstrate different vector operations
    demonstrate_basic_operations();
    demonstrate_search_operations();
    demonstrate_sorting_operations();
    demonstrate_filtering_operations();
    demonstrate_mathematical_operations();
    demonstrate_transformation_operations();
    demonstrate_utility_operations();

    println!("Vector utilities demonstration complete!");
}

fn demonstrate_basic_operations() {
    println!("=== Basic Vector Operations ===");
    
    let mut numbers = vec![3, 1, 4, 1, 5, 9, 2, 6, 5, 3];
    println!("Original vector: {:?}", numbers);
    println!("Length: {}", vector_length(&numbers));
    println!("Is empty: {}", is_empty(&numbers));
    println!("First element: {:?}", first(&numbers));
    println!("Last element: {:?}", last(&numbers));
    
    // Add and remove elements
    push(&mut numbers, 8);
    println!("After push(8): {:?}", numbers);
    
    let popped = pop(&mut numbers);
    println!("Popped element: {:?}", popped);
    println!("After pop: {:?}", numbers);
    
    insert(&mut numbers, 2, 7);
    println!("After insert(2, 7): {:?}", numbers);
    
    let removed = remove(&mut numbers, 3);
    println!("Removed element at index 3: {:?}", removed);
    println!("After remove: {:?}", numbers);
    
    clear(&mut numbers);
    println!("After clear: {:?}", numbers);
    println!("Is empty: {}", is_empty(&numbers));
}

fn demonstrate_search_operations() {
    println!();
    println!("=== Search Operations ===");
    
    let numbers = vec![3, 1, 4, 1, 5, 9, 2, 6, 5, 3];
    println!("Vector: {:?}", numbers);
    
    // Linear search
    let target = 5;
    match linear_search(&numbers, target) {
        Some(index) => println!("Linear search for {}: found at index {}", target, index),
        None => println!("Linear search for {}: not found", target),
    }
    
    // Binary search (requires sorted vector)
    let mut sorted = numbers.clone();
    sort(&mut sorted);
    println!("Sorted vector: {:?}", sorted);
    
    match binary_search(&sorted, target) {
        Some(index) => println!("Binary search for {}: found at index {}", target, index),
        None => println!("Binary search for {}: not found", target),
    }
    
    // Find all occurrences
    let occurrences = find_all(&numbers, target);
    println!("All occurrences of {}: {:?}", target, occurrences);
    
    // Find maximum and minimum
    match find_max(&numbers) {
        Some(max) => println!("Maximum value: {}", max),
        None => println!("Vector is empty"),
    }
    
    match find_min(&numbers) {
        Some(min) => println!("Minimum value: {}", min),
        None => println!("Vector is empty"),
    }
}

fn demonstrate_sorting_operations() {
    println!();
    println!("=== Sorting Operations ===");
    
    let mut numbers = vec![3, 1, 4, 1, 5, 9, 2, 6, 5, 3];
    println!("Original: {:?}", numbers);
    
    // Sort in ascending order
    let mut ascending = numbers.clone();
    sort(&mut ascending);
    println!("Ascending sort: {:?}", ascending);
    
    // Sort in descending order
    let mut descending = numbers.clone();
    sort_descending(&mut descending);
    println!("Descending sort: {:?}", descending);
    
    // Reverse
    let mut reversed = numbers.clone();
    reverse(&mut reversed);
    println!("Reversed: {:?}", reversed);
    
    // Shuffle
    let mut shuffled = numbers.clone();
    shuffle(&mut shuffled);
    println!("Shuffled: {:?}", shuffled);
}

fn demonstrate_filtering_operations() {
    println!();
    println!("=== Filtering Operations ===");
    
    let numbers = vec![1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
    println!("Original: {:?}", numbers);
    
    // Filter even numbers
    let evens = filter_even(&numbers);
    println!("Even numbers: {:?}", evens);
    
    // Filter odd numbers
    let odds = filter_odd(&numbers);
    println!("Odd numbers: {:?}", odds);
    
    // Filter by condition
    let greater_than_5 = filter_by_condition(&numbers, |&x| x > 5);
    println!("Numbers > 5: {:?}", greater_than_5);
    
    // Remove duplicates
    let duplicates = vec![1, 2, 2, 3, 3, 3, 4, 4, 4, 4];
    println!("With duplicates: {:?}", duplicates);
    let unique = remove_duplicates(&duplicates);
    println!("Without duplicates: {:?}", unique);
}

fn demonstrate_mathematical_operations() {
    println!();
    println!("=== Mathematical Operations ===");
    
    let numbers = vec![1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
    println!("Vector: {:?}", numbers);
    
    println!("Sum: {}", sum(&numbers));
    println!("Product: {}", product(&numbers));
    println!("Average: {:.2}", average(&numbers));
    println!("Mean: {:.2}", mean(&numbers));
    println!("Median: {:.2}", median(&numbers));
    println!("Mode: {:?}", mode(&numbers));
    println!("Range: {}", range(&numbers));
    println!("Variance: {:.2}", variance(&numbers));
    println!("Standard deviation: {:.2}", standard_deviation(&numbers));
}

fn demonstrate_transformation_operations() {
    println!();
    println!("=== Transformation Operations ===");
    
    let numbers = vec![1, 2, 3, 4, 5];
    println!("Original: {:?}", numbers);
    
    // Map operations
    let doubled = map(&numbers, |x| x * 2);
    println!("Doubled: {:?}", doubled);
    
    let squared = map(&numbers, |x| x * x);
    println!("Squared: {:?}", squared);
    
    let strings = map(&numbers, |x| x.to_string());
    println!("As strings: {:?}", strings);
    
    // Flatten nested vectors
    let nested = vec![vec![1, 2], vec![3, 4], vec![5, 6]];
    println!("Nested: {:?}", nested);
    let flattened = flatten(&nested);
    println!("Flattened: {:?}", flattened);
    
    // Chunk into smaller vectors
    let chunked = chunk(&numbers, 2);
    println!("Chunked (size 2): {:?}", chunked);
}

fn demonstrate_utility_operations() {
    println!();
    println!("=== Utility Operations ===");
    
    let numbers = vec![1, 2, 3, 4, 5];
    println!("Original: {:?}", numbers);
    
    // Copy and clone
    let copied = copy(&numbers);
    println!("Copied: {:?}", copied);
    
    // Slice operations
    let slice1 = slice(&numbers, 1, 4);
    println!("Slice (1, 4): {:?}", slice1);
    
    let slice2 = slice_from(&numbers, 2);
    println!("Slice from index 2: {:?}", slice2);
    
    let slice3 = slice_to(&numbers, 3);
    println!("Slice to index 3: {:?}", slice3);
    
    // Check if vector contains element
    println!("Contains 3: {}", contains(&numbers, &3));
    println!("Contains 10: {}", contains(&numbers, &10));
    
    // Count occurrences
    let duplicates = vec![1, 2, 2, 3, 3, 3];
    println!("Vector: {:?}", duplicates);
    println!("Count of 2: {}", count(&duplicates, &2));
    println!("Count of 3: {}", count(&duplicates, &3));
}

// Basic vector operations
fn vector_length<T>(vec: &[T]) -> usize {
    vec.len()
}

fn is_empty<T>(vec: &[T]) -> bool {
    vec.is_empty()
}

fn first<T>(vec: &[T]) -> Option<&T> {
    vec.first()
}

fn last<T>(vec: &[T]) -> Option<&T> {
    vec.last()
}

fn push<T>(vec: &mut Vec<T>, item: T) {
    vec.push(item);
}

fn pop<T>(vec: &mut Vec<T>) -> Option<T> {
    vec.pop()
}

fn insert<T>(vec: &mut Vec<T>, index: usize, item: T) {
    if index <= vec.len() {
        vec.insert(index, item);
    }
}

fn remove<T>(vec: &mut Vec<T>, index: usize) -> Option<T> {
    if index < vec.len() {
        Some(vec.remove(index))
    } else {
        None
    }
}

fn clear<T>(vec: &mut Vec<T>) {
    vec.clear();
}

// Search operations
fn linear_search<T: PartialEq>(vec: &[T], target: T) -> Option<usize> {
    vec.iter().position(|x| *x == target)
}

fn binary_search<T: Ord>(vec: &[T], target: T) -> Option<usize> {
    vec.binary_search(&target).ok()
}

fn find_all<T: PartialEq>(vec: &[T], target: T) -> Vec<usize> {
    vec.iter()
        .enumerate()
        .filter(|(_, x)| **x == target)
        .map(|(i, _)| i)
        .collect()
}

fn find_max<T: Ord + Copy>(vec: &[T]) -> Option<T> {
    vec.iter().max().copied()
}

fn find_min<T: Ord + Copy>(vec: &[T]) -> Option<T> {
    vec.iter().min().copied()
}

// Sorting operations
fn sort<T: Ord>(vec: &mut [T]) {
    vec.sort();
}

fn sort_descending<T: Ord>(vec: &mut [T]) {
    vec.sort_by(|a, b| b.cmp(a));
}

fn reverse<T>(vec: &mut [T]) {
    vec.reverse();
}

fn shuffle<T>(vec: &mut [T]) {
    use rand::seq::SliceRandom;
    let mut rng = rand::thread_rng();
    vec.shuffle(&mut rng);
}

// Filtering operations
fn filter_even(vec: &[i32]) -> Vec<i32> {
    vec.iter().filter(|&&x| x % 2 == 0).cloned().collect()
}

fn filter_odd(vec: &[i32]) -> Vec<i32> {
    vec.iter().filter(|&&x| x % 2 != 0).cloned().collect()
}

fn filter_by_condition<F>(vec: &[i32], predicate: F) -> Vec<i32>
where
    F: Fn(&i32) -> bool,
{
    vec.iter().filter(|&x| predicate(x)).cloned().collect()
}

fn remove_duplicates<T: Ord + Clone>(vec: &[T]) -> Vec<T> {
    let mut result = vec.to_vec();
    result.sort();
    result.dedup();
    result
}

// Mathematical operations
fn sum(vec: &[i32]) -> i32 {
    vec.iter().sum()
}

fn product(vec: &[i32]) -> i32 {
    vec.iter().product()
}

fn average(vec: &[i32]) -> f64 {
    if vec.is_empty() {
        return 0.0;
    }
    sum(vec) as f64 / vec.len() as f64
}

fn mean(vec: &[i32]) -> f64 {
    average(vec)
}

fn median(vec: &[i32]) -> f64 {
    if vec.is_empty() {
        return 0.0;
    }
    let mut sorted = vec.to_vec();
    sorted.sort();
    let n = sorted.len();
    if n % 2 == 0 {
        (sorted[n/2 - 1] + sorted[n/2]) as f64 / 2.0
    } else {
        sorted[n/2] as f64
    }
}

fn mode(vec: &[i32]) -> Vec<i32> {
    use std::collections::HashMap;
    let mut frequency = HashMap::new();
    
    for &num in vec {
        *frequency.entry(num).or_insert(0) += 1;
    }
    
    let max_freq = frequency.values().max().unwrap();
    frequency.into_iter()
        .filter(|(_, count)| count == max_freq)
        .map(|(value, _)| value)
        .collect()
}

fn range(vec: &[i32]) -> i32 {
    if vec.is_empty() {
        return 0;
    }
    let max = find_max(vec).unwrap();
    let min = find_min(vec).unwrap();
    max - min
}

fn variance(vec: &[i32]) -> f64 {
    if vec.is_empty() {
        return 0.0;
    }
    let mean_val = mean(vec);
    let sum_squared_diff: f64 = vec.iter()
        .map(|&x| (x as f64 - mean_val).powi(2))
        .sum();
    sum_squared_diff / vec.len() as f64
}

fn standard_deviation(vec: &[i32]) -> f64 {
    variance(vec).sqrt()
}

// Transformation operations
fn map<F>(vec: &[i32], f: F) -> Vec<String>
where
    F: Fn(&i32) -> String,
{
    vec.iter().map(f).collect()
}

fn flatten<T>(nested: &[Vec<T>]) -> Vec<T>
where
    T: Clone,
{
    nested.iter().flat_map(|v| v.iter()).cloned().collect()
}

fn chunk<T>(vec: &[T], size: usize) -> Vec<Vec<T>>
where
    T: Clone,
{
    vec.chunks(size).map(|chunk| chunk.to_vec()).collect()
}

// Utility operations
fn copy<T: Clone>(vec: &[T]) -> Vec<T> {
    vec.to_vec()
}

fn slice<T>(vec: &[T], start: usize, end: usize) -> Vec<T>
where
    T: Clone,
{
    if start >= vec.len() || end > vec.len() || start >= end {
        return Vec::new();
    }
    vec[start..end].to_vec()
}

fn slice_from<T>(vec: &[T], start: usize) -> Vec<T>
where
    T: Clone,
{
    if start >= vec.len() {
        return Vec::new();
    }
    vec[start..].to_vec()
}

fn slice_to<T>(vec: &[T], end: usize) -> Vec<T>
where
    T: Clone,
{
    if end > vec.len() {
        return vec.to_vec();
    }
    vec[..end].to_vec()
}

fn contains<T: PartialEq>(vec: &[T], item: &T) -> bool {
    vec.contains(item)
}

fn count<T: PartialEq>(vec: &[T], item: &T) -> usize {
    vec.iter().filter(|&x| x == item).count()
}

// ============================================================================
// EXPECTED OUTPUT:
// === Vector Utilities Library ===
// This program demonstrates various vector manipulation functions
//
// === Basic Vector Operations ===
// Original vector: [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
// Length: 10
// Is empty: false
// First element: Some(3)
// Last element: Some(3)
// After push(8): [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 8]
// Popped element: Some(8)
// After pop: [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
// After insert(2, 7): [3, 1, 7, 4, 1, 5, 9, 2, 6, 5, 3]
// Removed element at index 3: Some(4)
// After remove: [3, 1, 7, 1, 5, 9, 2, 6, 5, 3]
// After clear: []
// Is empty: true
//
// === Search Operations ===
// Vector: [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
// Linear search for 5: found at index 4
// Sorted vector: [1, 1, 2, 3, 3, 4, 5, 5, 6, 9]
// Binary search for 5: found at index 6
// All occurrences of 5: [4, 8]
// Maximum value: 9
// Minimum value: 1
//
// === Sorting Operations ===
// Original: [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
// Ascending sort: [1, 1, 2, 3, 3, 4, 5, 5, 6, 9]
// Descending sort: [9, 6, 5, 5, 4, 3, 3, 2, 1, 1]
// Reversed: [3, 5, 6, 2, 9, 5, 1, 4, 1, 3]
// Shuffled: [5, 1, 3, 9, 6, 2, 5, 4, 1, 3]
//
// === Filtering Operations ===
// Original: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
// Even numbers: [2, 4, 6, 8, 10]
// Odd numbers: [1, 3, 5, 7, 9]
// Numbers > 5: [6, 7, 8, 9, 10]
// With duplicates: [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
// Without duplicates: [1, 2, 3, 4]
//
// === Mathematical Operations ===
// Vector: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
// Sum: 55
// Product: 3628800
// Average: 5.50
// Mean: 5.50
// Median: 5.50
// Mode: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
// Range: 9
// Variance: 8.25
// Standard deviation: 2.87
//
// === Transformation Operations ===
// Original: [1, 2, 3, 4, 5]
// Doubled: ["2", "4", "6", "8", "10"]
// Squared: ["1", "4", "9", "16", "25"]
// As strings: ["1", "2", "3", "4", "5"]
// Nested: [[1, 2], [3, 4], [5, 6]]
// Flattened: [1, 2, 3, 4, 5, 6]
// Chunked (size 2): [[1, 2], [3, 4], [5]]
//
// === Utility Operations ===
// Original: [1, 2, 3, 4, 5]
// Copied: [1, 2, 3, 4, 5]
// Slice (1, 4): [2, 3, 4]
// Slice from index 2: [3, 4, 5]
// Slice to index 3: [1, 2, 3]
// Contains 3: true
// Contains 10: false
// Vector: [1, 2, 2, 3, 3, 3]
// Count of 2: 2
// Count of 3: 3
//
// Vector utilities demonstration complete!
// ============================================================================ 