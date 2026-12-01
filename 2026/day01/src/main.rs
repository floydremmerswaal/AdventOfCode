use std::collections::HashMap;
use std::fs;

use itertools::Itertools;

fn main() {
    let content =
        fs::read_to_string("../input/input01.txt").expect("Should have been able to read the file");

    let lines = content.lines();

    let mut id_counts = HashMap::new();

    for line in lines {
        let val = line.parse::<i32>().unwrap();

        id_counts.entry(val).and_modify(|e| *e += 1).or_insert(1);
    }

    let top_3: Vec<&i32> = id_counts
        .iter()
        .k_largest_by(3, |a, b| a.1.cmp(b.1))
        .map(|f| f.0)
        .collect();

    let flop_3: Vec<&i32> = id_counts
        .iter()
        .k_smallest_by(3, |a, b| a.1.cmp(b.1))
        .map(|f| f.0)
        .collect();

    print_solution(&top_3);
    print_solution(&flop_3);
}

fn print_solution(sol: &Vec<&i32>) {
    println!(
        "{} * {} * {} = {}",
        sol[0],
        sol[1],
        sol[2],
        sol[0] * sol[1] * sol[2]
    );
}
