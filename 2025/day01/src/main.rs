use colored::Colorize;
use std::io::{self, BufRead};

fn main() {
    let mut dial: i32 = 50;
    let mut password: u32 = 0;
    let stdin = io::stdin();

    println!(
        "The dial starts by pointing at {}",
        dial.to_string().white().bold()
    );
    for line in stdin.lock().lines() {
        let rotation = line.unwrap();
        let direction = &rotation[0..1];
        let distance: i32 = (&rotation[1..]).trim().parse().expect("Failed to parse!");

        print!(
            "The dial is rotated {} to point at ",
            rotation.white().bold()
        );
        if direction == "L" {
            dial = (dial - distance) % 100;
            if dial < 0 {
                dial += 100;
            }
            println!("{}", dial.to_string().white().bold());
        } else {
            dial = (dial + distance) % 100;
            println!("{}", dial.to_string().white().bold());
        }

        if dial == 0 {
            password += 1
        }
    }

    println!(
        "Actual password to open the door: {}",
        password.to_string().white().bold()
    )
}
