use colored::Colorize;
use std::io::{self, BufRead};

fn main() {
    let mut dial: i32 = 50;
    let mut part_one_password: i32 = 0;
    let mut part_two_password: i32 = 0;
    let stdin = io::stdin();

    println!(
        "The dial starts by pointing at {}",
        dial.to_string().white().bold()
    );
    for line in stdin.lock().lines() {
        let rotation = line.unwrap();
        let direction = &rotation[0..1];
        let distance: i32 = (&rotation[1..]).trim().parse().expect("Failed to parse!");

        let started_at_zero = if dial == 0 {true} else {false};

        print!(
            "The dial is rotated {} to point at ",
            rotation.white().bold()
        );
        if direction == "L" {
            dial = dial - distance;
        } else {
            dial = dial + distance;
        }

        // Calculate how many wraps there were.
        let mut zeros = dial.abs() / 100;

        // Handle edge case: crossed 0 to the left but not enough to wrap.
        if dial < 0 && !started_at_zero {
            zeros += 1;
        }

        dial = dial.rem_euclid(100);

        // If wrapped and ended on a 0, remove a wrap.
        if zeros > 0 && dial == 0 {
            zeros -= 1;
        }

        if zeros < 0 {
            panic!("ERROR!");
        }

        print!("{}", dial.to_string().white().bold());
        if zeros != 0 {
            println!("; during this rotation, it points at 0 {}", zeros.to_string().white().bold());
        } else {
            println!();
        }

        if dial == 0 {
            part_one_password += 1;
            zeros += 1;
        }
        part_two_password += zeros;
    }

    println!(
        "Part 1 - Actual password to open the door: {}",
        part_one_password.to_string().white().bold()
    );
    println!(
        "Part 2 - Actual password to open the door: {}",
        part_two_password.to_string().white().bold()
    );
}
