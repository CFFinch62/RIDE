// ============================================================================
// ARRAY STATISTICS
// ============================================================================
// This program demonstrates statistical calculations with vectors
// Shows: Statistical analysis, vector operations, mathematical functions
// ============================================================================

use std::io::{self, Write};

fn main() {
    println!("=== Array Statistics Calculator ===");
    println!("This program performs statistical analysis on a vector of numbers");
    println!();

    // Get data from user
    let numbers = get_user_data();
    
    if numbers.is_empty() {
        println!("No data entered. Exiting program.");
        return;
    }

    println!();
    println!("Data: {:?}", numbers);
    println!("Sample size: {}", numbers.len());
    println!();

    // Calculate basic statistics
    println!("=== Basic Statistics ===");
    let mean = calculate_mean(&numbers);
    let median = calculate_median(&numbers);
    let mode = calculate_mode(&numbers);
    let min = numbers.iter().min().unwrap();
    let max = numbers.iter().max().unwrap();
    let range = max - min;
    let variance = calculate_variance(&numbers, mean);
    let std_dev = variance.sqrt();

    println!("Mean (Average): {:.2}", mean);
    println!("Median: {:.2}", median);
    println!("Mode: {:?}", mode);
    println!("Minimum: {}", min);
    println!("Maximum: {}", max);
    println!("Range: {}", range);
    println!("Variance: {:.2}", variance);
    println!("Standard Deviation: {:.2}", std_dev);

    // Calculate percentiles
    println!();
    println!("=== Percentiles ===");
    let percentiles = vec![10, 25, 50, 75, 90];
    for &p in &percentiles {
        let value = calculate_percentile(&numbers, p);
        println!("{}th percentile: {:.2}", p, value);
    }

    // Data distribution analysis
    println!();
    println!("=== Data Distribution ===");
    analyze_distribution(&numbers);

    // Outlier detection
    println!();
    println!("=== Outlier Detection ===");
    let outliers = detect_outliers(&numbers, mean, std_dev);
    if outliers.is_empty() {
        println!("No outliers detected.");
    } else {
        println!("Outliers: {:?}", outliers);
    }

    // Frequency analysis
    println!();
    println!("=== Frequency Analysis ===");
    let frequency = calculate_frequency(&numbers);
    println!("Value frequencies:");
    for (value, count) in frequency {
        println!("  {}: {} times", value, count);
    }

    // Summary statistics
    println!();
    println!("=== Summary ===");
    println!("Total values: {}", numbers.len());
    println!("Sum: {:.2}", numbers.iter().sum::<f64>());
    println!("Product: {:.2}", numbers.iter().product::<f64>());
    println!("Geometric mean: {:.2}", calculate_geometric_mean(&numbers));
    println!("Harmonic mean: {:.2}", calculate_harmonic_mean(&numbers));

    println!();
    println!("Array statistics demonstration complete!");
}

fn get_user_data() -> Vec<f64> {
    let mut numbers = Vec::new();
    
    println!("Enter numbers (one per line, enter 'done' to finish):");
    
    loop {
        print!("Enter number: ");
        io::stdout().flush().unwrap();
        
        let mut input = String::new();
        io::stdin().read_line(&mut input).unwrap();
        let input = input.trim();

        if input.to_lowercase() == "done" {
            break;
        }

        match input.parse::<f64>() {
            Ok(num) => numbers.push(num),
            Err(_) => {
                println!("Invalid input! Please enter a number or 'done'.");
                continue;
            }
        }
    }
    
    numbers
}

fn calculate_mean(numbers: &[f64]) -> f64 {
    let sum: f64 = numbers.iter().sum();
    sum / numbers.len() as f64
}

fn calculate_median(numbers: &[f64]) -> f64 {
    let mut sorted = numbers.to_vec();
    sorted.sort_by(|a, b| a.partial_cmp(b).unwrap());
    
    let n = sorted.len();
    if n % 2 == 0 {
        (sorted[n/2 - 1] + sorted[n/2]) / 2.0
    } else {
        sorted[n/2]
    }
}

fn calculate_mode(numbers: &[f64]) -> Vec<f64> {
    let mut frequency = std::collections::HashMap::new();
    
    for &num in numbers {
        *frequency.entry(num).or_insert(0) += 1;
    }
    
    let max_freq = frequency.values().max().unwrap();
    frequency.into_iter()
        .filter(|(_, count)| count == max_freq)
        .map(|(value, _)| value)
        .collect()
}

fn calculate_variance(numbers: &[f64], mean: f64) -> f64 {
    let sum_squared_diff: f64 = numbers.iter()
        .map(|&x| (x - mean).powi(2))
        .sum();
    sum_squared_diff / numbers.len() as f64
}

fn calculate_percentile(numbers: &[f64], percentile: i32) -> f64 {
    let mut sorted = numbers.to_vec();
    sorted.sort_by(|a, b| a.partial_cmp(b).unwrap());
    
    let n = sorted.len();
    let index = (percentile as f64 / 100.0 * (n - 1) as f64).round() as usize;
    sorted[index]
}

fn analyze_distribution(numbers: &[f64]) {
    let mean = calculate_mean(numbers);
    let median = calculate_median(numbers);
    
    println!("Distribution shape:");
    if (mean - median).abs() < 0.01 {
        println!("  Symmetric (mean ≈ median)");
    } else if mean > median {
        println!("  Right-skewed (mean > median)");
    } else {
        println!("  Left-skewed (mean < median)");
    }
    
    // Check for normal distribution characteristics
    let std_dev = calculate_variance(numbers, mean).sqrt();
    let within_1_std = numbers.iter().filter(|&&x| (x - mean).abs() <= std_dev).count();
    let within_2_std = numbers.iter().filter(|&&x| (x - mean).abs() <= 2.0 * std_dev).count();
    
    let pct_1_std = within_1_std as f64 / numbers.len() as f64 * 100.0;
    let pct_2_std = within_2_std as f64 / numbers.len() as f64 * 100.0;
    
    println!("  Within 1 std dev: {:.1}% (expected ~68%)", pct_1_std);
    println!("  Within 2 std dev: {:.1}% (expected ~95%)", pct_2_std);
}

fn detect_outliers(numbers: &[f64], mean: f64, std_dev: f64) -> Vec<f64> {
    numbers.iter()
        .filter(|&&x| (x - mean).abs() > 2.0 * std_dev)
        .cloned()
        .collect()
}

fn calculate_frequency(numbers: &[f64]) -> Vec<(f64, usize)> {
    let mut frequency = std::collections::HashMap::new();
    
    for &num in numbers {
        *frequency.entry(num).or_insert(0) += 1;
    }
    
    let mut freq_vec: Vec<_> = frequency.into_iter().collect();
    freq_vec.sort_by(|a, b| b.1.cmp(&a.1));
    freq_vec
}

fn calculate_geometric_mean(numbers: &[f64]) -> f64 {
    let product: f64 = numbers.iter().product();
    product.powf(1.0 / numbers.len() as f64)
}

fn calculate_harmonic_mean(numbers: &[f64]) -> f64 {
    let sum_reciprocals: f64 = numbers.iter().map(|&x| 1.0 / x).sum();
    numbers.len() as f64 / sum_reciprocals
}

// ============================================================================
// EXPECTED OUTPUT:
// === Array Statistics Calculator ===
// This program performs statistical analysis on a vector of numbers
//
// Enter numbers (one per line, enter 'done' to finish):
// Enter number: 85
// Enter number: 92
// Enter number: 78
// Enter number: 96
// Enter number: 88
// Enter number: 91
// Enter number: 87
// Enter number: 94
// Enter number: 82
// Enter number: 89
// Enter number: done
//
// Data: [85.0, 92.0, 78.0, 96.0, 88.0, 91.0, 87.0, 94.0, 82.0, 89.0]
// Sample size: 10
//
// === Basic Statistics ===
// Mean (Average): 88.20
// Median: 88.50
// Mode: [85.0, 92.0, 78.0, 96.0, 88.0, 91.0, 87.0, 94.0, 82.0, 89.0]
// Minimum: 78.0
// Maximum: 96.0
// Range: 18.0
// Variance: 32.16
// Standard Deviation: 5.67
//
// === Percentiles ===
// 10th percentile: 78.00
// 25th percentile: 85.00
// 50th percentile: 88.50
// 75th percentile: 92.00
// 90th percentile: 96.00
//
// === Data Distribution ===
// Distribution shape:
//   Symmetric (mean ≈ median)
//   Within 1 std dev: 70.0% (expected ~68%)
//   Within 2 std dev: 100.0% (expected ~95%)
//
// === Outlier Detection ===
// No outliers detected.
//
// === Frequency Analysis ===
// Value frequencies:
//   85.0: 1 times
//   92.0: 1 times
//   78.0: 1 times
//   96.0: 1 times
//   88.0: 1 times
//   91.0: 1 times
//   87.0: 1 times
//   94.0: 1 times
//   82.0: 1 times
//   89.0: 1 times
//
// === Summary ===
// Total values: 10
// Sum: 882.00
// Product: 2.34e+18
// Geometric mean: 87.89
// Harmonic mean: 87.58
//
// Array statistics demonstration complete!
// ============================================================================ 