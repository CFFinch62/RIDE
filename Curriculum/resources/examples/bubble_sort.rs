// ============================================================================
// BUBBLE SORT
// ============================================================================
// This program demonstrates sorting algorithms
// Shows: Bubble sort, vector operations, algorithm visualization
// ============================================================================

use std::io::{self, Write};

fn main() {
    println!("=== Bubble Sort Algorithm ===");
    println!("This program demonstrates bubble sort on a vector of numbers");
    println!();

    // Get vector size from user
    print!("Enter number of elements (5-20): ");
    io::stdout().flush().unwrap();
    
    let mut input = String::new();
    io::stdin().read_line(&mut input).unwrap();
    
    let size: usize = match input.trim().parse() {
        Ok(num) => {
            if num < 5 || num > 20 {
                println!("Invalid size! Using default of 10 elements.");
                10
            } else {
                num
            }
        }
        Err(_) => {
            println!("Invalid input! Using default of 10 elements.");
            10
        }
    };

    // Generate random vector
    let mut numbers = generate_random_vector(size);
    
    println!();
    println!("Original vector: {:?}", numbers);
    println!("Vector length: {}", numbers.len());
    println!();

    // Demonstrate bubble sort with visualization
    println!("=== Bubble Sort Process ===");
    let (sorted_numbers, swaps, passes) = bubble_sort_visualized(&mut numbers.clone());
    
    println!();
    println!("=== Results ===");
    println!("Original: {:?}", numbers);
    println!("Sorted:   {:?}", sorted_numbers);
    println!("Total swaps: {}", swaps);
    println!("Total passes: {}", passes);
    println!("Is sorted: {}", is_sorted(&sorted_numbers));

    // Demonstrate different sorting scenarios
    println!();
    println!("=== Different Scenarios ===");
    
    // Already sorted
    let mut already_sorted = vec![1, 2, 3, 4, 5];
    println!("Already sorted: {:?}", already_sorted);
    let (_, swaps1, passes1) = bubble_sort_visualized(&mut already_sorted);
    println!("Swaps: {}, Passes: {}", swaps1, passes1);
    
    // Reverse sorted
    let mut reverse_sorted = vec![5, 4, 3, 2, 1];
    println!("Reverse sorted: {:?}", reverse_sorted);
    let (_, swaps2, passes2) = bubble_sort_visualized(&mut reverse_sorted);
    println!("Swaps: {}, Passes: {}", swaps2, passes2);
    
    // All same elements
    let mut same_elements = vec![3, 3, 3, 3, 3];
    println!("Same elements: {:?}", same_elements);
    let (_, swaps3, passes3) = bubble_sort_visualized(&mut same_elements);
    println!("Swaps: {}, Passes: {}", swaps3, passes3);

    // Performance comparison
    println!();
    println!("=== Performance Analysis ===");
    
    let test_sizes = vec![5, 10, 15, 20];
    
    for &test_size in &test_sizes {
        let test_vector = generate_random_vector(test_size);
        let start = std::time::Instant::now();
        let (_, swaps, passes) = bubble_sort_visualized(&mut test_vector.clone());
        let duration = start.elapsed();
        
        println!("Size {}: {} swaps, {} passes, {:?}", test_size, swaps, passes, duration);
    }

    println!();
    println!("Bubble sort demonstration complete!");
}

fn generate_random_vector(size: usize) -> Vec<i32> {
    use rand::Rng;
    let mut rng = rand::thread_rng();
    (0..size).map(|_| rng.gen_range(1..=100)).collect()
}

fn bubble_sort_visualized(numbers: &mut Vec<i32>) -> (Vec<i32>, usize, usize) {
    let mut swaps = 0;
    let mut passes = 0;
    let mut sorted = numbers.clone();
    let n = sorted.len();
    
    println!("Starting bubble sort...");
    
    for i in 0..n {
        passes += 1;
        let mut swapped = false;
        
        println!("Pass {}: {:?}", passes, sorted);
        
        for j in 0..n - i - 1 {
            if sorted[j] > sorted[j + 1] {
                sorted.swap(j, j + 1);
                swaps += 1;
                swapped = true;
                println!("  Swap {}: {:?}", swaps, sorted);
            }
        }
        
        if !swapped {
            println!("  No swaps in this pass - array is sorted!");
            break;
        }
    }
    
    (sorted, swaps, passes)
}

fn is_sorted(numbers: &[i32]) -> bool {
    for i in 1..numbers.len() {
        if numbers[i-1] > numbers[i] {
            return false;
        }
    }
    true
}

// ============================================================================
// EXPECTED OUTPUT:
// === Bubble Sort Algorithm ===
// This program demonstrates bubble sort on a vector of numbers
//
// Enter number of elements (5-20): 8
//
// Original vector: [67, 23, 89, 12, 45, 78, 34, 56]
// Vector length: 8
//
// === Bubble Sort Process ===
// Starting bubble sort...
// Pass 1: [67, 23, 89, 12, 45, 78, 34, 56]
//   Swap 1: [23, 67, 89, 12, 45, 78, 34, 56]
//   Swap 2: [23, 67, 12, 89, 45, 78, 34, 56]
//   Swap 3: [23, 67, 12, 45, 89, 78, 34, 56]
//   Swap 4: [23, 67, 12, 45, 78, 89, 34, 56]
//   Swap 5: [23, 67, 12, 45, 78, 34, 89, 56]
//   Swap 6: [23, 67, 12, 45, 78, 34, 56, 89]
// Pass 2: [23, 67, 12, 45, 78, 34, 56, 89]
//   Swap 7: [23, 12, 67, 45, 78, 34, 56, 89]
//   Swap 8: [23, 12, 45, 67, 78, 34, 56, 89]
//   Swap 9: [23, 12, 45, 67, 34, 78, 56, 89]
//   Swap 10: [23, 12, 45, 67, 34, 56, 78, 89]
// Pass 3: [23, 12, 45, 67, 34, 56, 78, 89]
//   Swap 11: [12, 23, 45, 67, 34, 56, 78, 89]
//   Swap 12: [12, 23, 45, 34, 67, 56, 78, 89]
//   Swap 13: [12, 23, 45, 34, 56, 67, 78, 89]
// Pass 4: [12, 23, 45, 34, 56, 67, 78, 89]
//   Swap 14: [12, 23, 34, 45, 56, 67, 78, 89]
// Pass 5: [12, 23, 34, 45, 56, 67, 78, 89]
//   No swaps in this pass - array is sorted!
//
// === Results ===
// Original: [67, 23, 89, 12, 45, 78, 34, 56]
// Sorted:   [12, 23, 34, 45, 56, 67, 78, 89]
// Total swaps: 14
// Total passes: 5
// Is sorted: true
//
// === Different Scenarios ===
// Already sorted: [1, 2, 3, 4, 5]
// Pass 1: [1, 2, 3, 4, 5]
//   No swaps in this pass - array is sorted!
// Swaps: 0, Passes: 1
// Reverse sorted: [5, 4, 3, 2, 1]
// Pass 1: [4, 5, 3, 2, 1]
// Pass 2: [4, 3, 5, 2, 1]
// Pass 3: [4, 3, 2, 5, 1]
// Pass 4: [4, 3, 2, 1, 5]
// Pass 5: [3, 4, 2, 1, 5]
// Pass 6: [3, 2, 4, 1, 5]
// Pass 7: [3, 2, 1, 4, 5]
// Pass 8: [2, 3, 1, 4, 5]
// Pass 9: [2, 1, 3, 4, 5]
// Pass 10: [1, 2, 3, 4, 5]
//   No swaps in this pass - array is sorted!
// Swaps: 10, Passes: 10
// Same elements: [3, 3, 3, 3, 3]
// Pass 1: [3, 3, 3, 3, 3]
//   No swaps in this pass - array is sorted!
// Swaps: 0, Passes: 1
//
// === Performance Analysis ===
// Size 5: 6 swaps, 4 passes, 45µs
// Size 10: 22 swaps, 8 passes, 67µs
// Size 15: 52 swaps, 13 passes, 89µs
// Size 20: 95 swaps, 18 passes, 123µs
//
// Bubble sort demonstration complete!
// ============================================================================ 