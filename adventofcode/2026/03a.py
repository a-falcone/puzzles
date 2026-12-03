#!/usr/bin/env python3

def load_data(filename: str) -> list:
    data = set()
    length, height = 0, 0
    with open(filename, "r") as f:
        for row, line in enumerate(f):
            line = line.strip()
            length = max(length, len(line))
            height = row + 1
            for col, char in enumerate(line):
                if char == '#':
                    data.add((row,col))
    return data, length, height

def count_squares(data: set, length: int, height: int) -> int:
    squares = 0
    for y in range(length - 1):
        for x in range(height - 1):
            if (y, x) not in data:
                continue
            for d in range(1, min(length - x, height - y)):
                if (y, x + d) in data and (y + d, x) in data and (y + d, x + d) in data:
                    squares += 1

    return squares

if __name__ == "__main__":
    data, length, height = load_data("03.data")

    print(count_squares(data, length, height))

"""
--- Day 3: Foggy Forest ---

The train comes to a stop in a large, misty forest. The Elves are here for petrichor, and they need the highest quality petrichor possible. The best petrichor comes from natural forests, but the Elves are having trouble remembering whether this part of the forest is natural or artificial.

The local afforestation protocols call for trees in artificial forests to be somewhat evenly spaced, causing them to sometimes appear in predictable arrangements. Even if the forest has been left unattended for a while, these predictable arrangements can sometimes still be detected.

That's where you come in. The Elves hand you a map of all of the trees in the area (your puzzle input).

The map is a grid where each position either contains a tree (#) or just ground (.). Your job is to count the number of times that four trees occur exactly at the four corners of a grid-aligned square.

For example, each of these small maps contains one square:

#...#
.....
.....
.....
#...#

.#..#
.....
.....
.#..#
.....

.....
.....
.##..
.##..
.....

#.###
.##.#
##.##
.#.#.
.##.#

These maps each contain two squares:

#..#
.##.
.##.
#..#

#...#
.....
..#.#
.....
#.#.#

#...#..
.......
..#...#
.......
#...#..
.......
..#...#

.##..
.##.#
.....
#.##.
..##.

This map contains 5 squares (four small and one large):

#.#.#
.....
#.#.#
.....
#.#.#

This map contains 30 squares:

#####
#####
#####
#####
#####

Analyze your map of all the trees in the area. How many squares does the map contain?
"""
