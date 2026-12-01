use std::{
    cmp::{max, min},
    collections::HashMap,
    fs::File,
    io::{BufReader, prelude::*},
    path::Path,
};

use std::collections::HashSet;

fn lines_from_file(filename: impl AsRef<Path>) -> Vec<String> {
    let file = File::open(filename).expect("no such file");
    let buf = BufReader::new(file);
    buf.lines()
        .map(|l| l.expect("Could not parse line"))
        .collect()
}

fn parse_line(line: String) -> (usize, usize) {
    let mut parts = line.split(',');
    let l = parts.next().unwrap().parse::<usize>().unwrap();
    let r = parts.next().unwrap().parse::<usize>().unwrap();
    return (l, r);
}

fn is_green(red_tiles: &[(usize, usize)], tile: (usize, usize)) -> bool {
    let mut x = tile.0;
    let mut y = tile.1;

    let mut count = 0;

    for dir in [(0, 1), (1, 0), (0, -1), (-1, 0)] {
        let mut step = 1;
        loop {
            let new_x = x as i64 + (dir.0 as i64 * step);
            let new_y = y as i64 + (dir.1 as i64 * step);

            if new_x < 0 || new_y < 0 {
                return false;
            }
        }
    }

    return false;
}

fn contains_only_green(
    red_tiles: &HashSet<(usize, usize)>,
    tile_1: (usize, usize),
    tile_2: (usize, usize),
) -> bool {
    // check if all lines connecting the lu and rd are green

    // I don't think these work yet
    for i in tile_1.0..tile_2.0 {
        if !is_green(red_tiles, (i, tile1.1)) {
            return false;
        }
    }
    for i in tile_1.0..tile_2.0 {
        if !is_green(red_tiles, (i, tile1.1)) {
            return false;
        }
    }
    for i in tile_1.0..tile_2.0 {
        if !is_green(red_tiles, (i, tile1.1)) {
            return false;
        }
    }
    for i in tile_1.0..tile_2.0 {
        if !is_green(red_tiles, (i, tile1.1)) {
            return false;
        }
    }

    return true;
}

fn main() {
    let points: Vec<(usize, usize)> = lines_from_file("input/input.txt")
        .iter()
        .map(|line| parse_line(line.to_string()))
        .collect();

    let mut red_tiles = HashSet::new();

    for i in 0..points.len() {
        red_tiles.insert(points[i]);
    }

    let mut largest = 0;

    let mut tiles: Vec<((usize, usize), (usize, usize), usize)> = vec![];

    for i in 0..points.len() {
        for j in 1..points.len() {
            let x1 = points[i].0;
            let y1 = points[i].1;
            let x2 = points[j].0;
            let y2 = points[j].1;

            let point_lu = (min(x1, x2), min(y1, y2));
            let point_rd = (max(x1, x2), max(y1, y2));

            let size = (point_rd.0 - point_lu.0 + 1) * (point_rd.1 - point_lu.1 + 1);

            largest = max(largest, size);

            tiles.push((point_lu, point_rd, size));
        }
    }

    println!("Solution to part 1: {}", largest);

    tiles.sort_by_key(|f| f.2);

    for tile in tiles {
        if contains_only_green(&red_tiles, tile.0, tile.1) {
            println!("Solution to part 2: {}", tile.2);
            break;
        }
    }
}
