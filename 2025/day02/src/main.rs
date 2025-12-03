use colored::Colorize;
use std::io::{self, BufRead};
use termimad::crossterm::style::{Attribute::*, Color::*};
use termimad::*;

fn invalid_id(id: u64) -> bool {
    let id_string = id.to_string();
    if id_string.len() % 2 != 0 {
        return false;
    }
    let half = id_string.len() / 2;
    // id_string.bytes().take(half).eq(id_string.bytes().take(half));
    return id_string[0..half] == id_string[half..];
    // while a < b {
    //     if id_string[a] != id_string[b] {
    //         return false;
    //     }
    //     a += 1;
    //     b -= 1;
    // }
}

fn get_invalid_ids(start: String, end: String) -> Vec<u64> {
    let start_num: u64 = start.trim().parse().expect("Failed to parse!");
    let end_num: u64 = end.trim().parse().expect("Failed to parse!");
    let mut invalid_ids: Vec<u64> = Vec::new();

    for n in start_num..=end_num {
        if invalid_id(n) {
            invalid_ids.push(n);
        }
    }

    return invalid_ids;
}

fn main() {
    let stdin = io::stdin();
    let mut skin = MadSkin::default();
    // skin.inline_code.set_fg(White);
    // skin.inline_code.add_attr(Bold);

    let mut all_invalid_ids: Vec<u64> = Vec::new();
    for line in stdin.lock().lines() {
        for product_id_range in line.unwrap().split(",") {

            let parts: Vec<&str> = product_id_range.split("-").collect();

            let range_invalid_ids = get_invalid_ids(parts[0].to_string(), parts[1].to_string());
            mad_print_inline!(&skin, "`$0` has $1 invalid ID(s)", product_id_range, range_invalid_ids.len());
            println!();
            all_invalid_ids.extend(range_invalid_ids);
        }
    }

    let sum: u64 = all_invalid_ids.iter().sum();
    skin.inline_code.set_fg(White);
    skin.inline_code.add_attr(Bold);
    mad_print_inline!(&skin, "Adding up all the invalid IDs in this example produces `$0`", sum);
    println!();
}
