// ============================================================================
// GRADE CALCULATOR
// ============================================================================
// This program demonstrates if-else statements and nested conditions
// Shows: IF-THEN-ELSE, nested conditions, input validation, string operations
// ============================================================================

use std::io::{self, Write};

fn main() {
    println!("=== Grade Calculator ===");
    println!("Enter student scores (enter -1 to finish):");
    println!();

    let mut total_students = 0;
    let mut total_score = 0.0;

    loop {
        print!("Enter score for student {} (0-100): ", total_students + 1);
        io::stdout().flush().unwrap();
        
        let mut input = String::new();
        io::stdin().read_line(&mut input).unwrap();
        
        let score: f64 = match input.trim().parse() {
            Ok(num) => num,
            Err(_) => {
                println!("Invalid score! Please enter a value between 0 and 100.");
                continue;
            }
        };

        if score == -1.0 {
            break;
        }

        if score < 0.0 || score > 100.0 {
            println!("Invalid score! Please enter a value between 0 and 100.");
        } else {
            total_students += 1;
            total_score += score;

            let letter_grade = get_letter_grade(score);
            let final_grade = add_plus_minus(letter_grade, score);

            println!("Student {}: {:.1}% = {}", total_students, score, final_grade);
        }
    }

    if total_students > 0 {
        let class_average = total_score / total_students as f64;

        println!();
        println!("=== Class Summary ===");
        println!("Total students: {}", total_students);
        println!("Class average: {:.2}%", class_average);

        // Determine class performance level
        if class_average >= 90.0 {
            println!("Class performance: Excellent");
        } else if class_average >= 80.0 {
            println!("Class performance: Good");
        } else if class_average >= 70.0 {
            println!("Class performance: Satisfactory");
        } else if class_average >= 60.0 {
            println!("Class performance: Needs Improvement");
        } else {
            println!("Class performance: Poor");
        }
    } else {
        println!("No valid scores entered.");
    }

    println!("Thank you for using Grade Calculator!");
}

fn get_letter_grade(score: f64) -> &'static str {
    if score >= 90.0 {
        "A"
    } else if score >= 80.0 {
        "B"
    } else if score >= 70.0 {
        "C"
    } else if score >= 60.0 {
        "D"
    } else {
        "F"
    }
}

fn add_plus_minus(letter_grade: &str, score: f64) -> String {
    if letter_grade == "F" {
        return letter_grade.to_string();
    }

    let remainder = (score % 10.0) as i32;
    if remainder >= 7 {
        format!("{}+", letter_grade)
    } else if remainder <= 2 {
        format!("{}-", letter_grade)
    } else {
        letter_grade.to_string()
    }
}

// ============================================================================
// EXPECTED OUTPUT:
// === Grade Calculator ===
// Enter student scores (enter -1 to finish):
//
// Enter score for student 1 (0-100): 95
// Student 1: 95.0% = A
// Enter score for student 2 (0-100): 87
// Student 2: 87.0% = B+
// Enter score for student 3 (0-100): 72
// Student 3: 72.0% = C-
// Enter score for student 4 (0-100): 55
// Student 4: 55.0% = F
// Enter score for student 5 (0-100): -1
//
// === Class Summary ===
// Total students: 4
// Class average: 77.25%
// Class performance: Satisfactory
// Thank you for using Grade Calculator!
// ============================================================================ 