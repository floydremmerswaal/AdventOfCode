use std::fs;

use itertools::Itertools;

fn main() {
    let content =
        fs::read_to_string("../input/input01.txt").expect("Should have been able to read the file");

    let id_counts = content
        .lines()
        .map(|line| line.trim().parse::<i32>().unwrap())
        .counts();

    let top_3: Vec<i32> = id_counts
        .iter()
        .k_largest_by(3, |a, b| a.1.cmp(b.1))
        .map(|(&id, _)| id)
        .collect();

    let flop_3: Vec<i32> = id_counts
        .iter()
        .k_smallest_by(3, |a, b| a.1.cmp(b.1))
        .map(|(&id, _)| id)
        .collect();

    print_solution(&top_3);
    print_solution(&flop_3);
}

fn print_solution(sol: &[i32]) {
    println!(
        "{} * {} * {} = {}",
        sol[0],
        sol[1],
        sol[2],
        sol[0] * sol[1] * sol[2]
    );
}
