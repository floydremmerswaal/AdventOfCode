use std::{
    collections::HashSet,
    fs::File,
    io::{BufReader, prelude::*},
    path::Path,
};

use std::collections::HashMap;

fn lines_from_file(filename: impl AsRef<Path>) -> Vec<String> {
    let file = File::open(filename).expect("no such file");
    let buf = BufReader::new(file);
    buf.lines()
        .map(|l| l.expect("Could not parse line"))
        .collect()
}

fn main() {
    let content = lines_from_file("input/test.txt");
    let mut connections = HashMap::new();

    for line in content {
        let (source, dests) = line.split_once(':').unwrap();

        let mut dest_vec = vec![];

        for dest in dests.split(' ') {
            dest_vec.push(dest.to_string());
        }

        connections.insert(source.to_string(), dest_vec);
    }

    let mut queue: HashSet<String> = HashSet::new();
    let mut count = 0;

    queue.insert("you".to_string());

    loop {
        if item.is_none() {
            break;
        }

        let cur = item.unwrap();

        let new_items = connections.get(&cur).unwrap();
    }
}
