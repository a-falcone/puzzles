#!/usr/bin/env python3

def load_data(filename: str) -> list:
    data = []
    with open(filename, "r") as f:
        for line in f:
            data.append(tuple(map(int,line.split(','))))
    return data

def area(i, j):
    return (abs(i[0] - j[0]) + 1) * (abs(i[1] - j[1]) + 1)

def lines_cross(horizontal_line, vertical_line):
    hpoint1, hpoint2 = sorted(horizontal_line)
    vpoint1, vpoint2 = sorted(vertical_line)
    return hpoint1[0] < vpoint1[0] < hpoint2[0] and\
            vpoint1[1] < hpoint1[1] < vpoint2[1]

def is_inside(i, j, vertical_lines, horizontal_lines, minx):
    if i[0] == j[0] or i[1] == j[1]:
        #not writing the algorithm for answers with one side of length 1
        return False
    
    #inset test rectangles corners by a bit. if they cross a line, the rectangle can't be inside shape
    left = min(i[0], j[0]) + .1
    right = max(i[0], j[0]) - .1
    top = max(i[1], j[1]) - .1
    bottom = min(i[1], j[1]) + .1

    for vertical_line in vertical_lines:
        if lines_cross(((left, top),(right, top)), vertical_line):
            return False
        if lines_cross(((left, bottom),(right, bottom)), vertical_line):
            return False

    for horizontal_line in horizontal_lines:
        if lines_cross(horizontal_line, ((left, top), (left, bottom))):
            return False
        if lines_cross(horizontal_line, ((right, top), (right, bottom))):
            return False

    rectangle_center = ((left + right)/2 + .1, (top + bottom)/2 + .1)
    outside = (minx, (top + bottom)/2 + .1)
    crossing_count = 0
    for vertical_line in vertical_lines:
        if lines_cross((outside, rectangle_center), vertical_line):
            crossing_count += 1

    return crossing_count % 2 == 1

def make_lines(data):
    vertical_lines = []
    horizontal_lines = []

    for i in range(0, len(data)):
        tile1 = data[i-1]
        tile2 = data[i]
        if tile1[0] == tile2[0]:
            vertical_lines.append((tile1, tile2))
        elif tile1[1] == tile2[1]:
            horizontal_lines.append((tile1, tile2))
        else:
            raise ValueError(f'Non orthogonal line: {tile1}, {tile2}')

    return vertical_lines, horizontal_lines

def find_min_x(data):
    minx = data[0][0]
    for point in data:
        minx = min(minx, point[0])
    return minx

if __name__ == "__main__":
    data = load_data("09.data")

    answer = 0

    vertical_lines, horizontal_lines = make_lines(data)
    minx = find_min_x(data) - 1

    for i in range(len(data) - 1):
        for j in range(i+1, len(data)):
            if is_inside(data[i], data[j], vertical_lines, horizontal_lines, minx):
                answer = max(answer, area(data[i], data[j]))
    print(answer)

"""
--- Day 9: Movie Theater ---

You slide down the firepole in the corner of the playground and land in the North Pole base movie theater!

The movie theater has a big tile floor with an interesting pattern. Elves here are redecorating the theater by switching out some of the square tiles in the big grid they form. Some of the tiles are red; the Elves would like to find the largest rectangle that uses red tiles for two of its opposite corners. They even have a list of where the red tiles are located in the grid (your puzzle input).

For example:

7,1
11,1
11,7
9,7
9,5
2,5
2,3
7,3

Showing red tiles as # and other tiles as ., the above arrangement of red tiles would look like this:

..............
.......#...#..
..............
..#....#......
..............
..#......#....
..............
.........#.#..
..............

You can choose any two red tiles as the opposite corners of your rectangle; your goal is to find the largest rectangle possible.

For example, you could make a rectangle (shown as O) with an area of 24 between 2,5 and 9,7:

..............
.......#...#..
..............
..#....#......
..............
..OOOOOOOO....
..OOOOOOOO....
..OOOOOOOO.#..
..............

Or, you could make a rectangle with area 35 between 7,1 and 11,7:

..............
.......OOOOO..
.......OOOOO..
..#....OOOOO..
.......OOOOO..
..#....OOOOO..
.......OOOOO..
.......OOOOO..
..............

You could even make a thin rectangle with an area of only 6 between 7,3 and 2,3:

..............
.......#...#..
..............
..OOOOOO......
..............
..#......#....
..............
.........#.#..
..............

Ultimately, the largest rectangle you can make in this example has area 50. One way to do this is between 2,5 and 11,1:

..............
..OOOOOOOOOO..
..OOOOOOOOOO..
..OOOOOOOOOO..
..OOOOOOOOOO..
..OOOOOOOOOO..
..............
.........#.#..
..............

Using two red tiles as opposite corners, what is the largest area of any rectangle you can make?

--- Part Two ---

The Elves just remembered: they can only switch out tiles that are red or green. So, your rectangle can only include red or green tiles.

In your list, every red tile is connected to the red tile before and after it by a straight line of green tiles. The list wraps, so the first red tile is also connected to the last red tile. Tiles that are adjacent in your list will always be on either the same row or the same column.

Using the same example as before, the tiles marked X would be green:

..............
.......#XXX#..
.......X...X..
..#XXXX#...X..
..X........X..
..#XXXXXX#.X..
.........X.X..
.........#X#..
..............

In addition, all of the tiles inside this loop of red and green tiles are also green. So, in this example, these are the green tiles:

..............
.......#XXX#..
.......XXXXX..
..#XXXX#XXXX..
..XXXXXXXXXX..
..#XXXXXX#XX..
.........XXX..
.........#X#..
..............

The remaining tiles are never red nor green.

The rectangle you choose still must have red tiles in opposite corners, but any other tiles it includes must now be red or green. This significantly limits your options.

For example, you could make a rectangle out of red and green tiles with an area of 15 between 7,3 and 11,1:

..............
.......OOOOO..
.......OOOOO..
..#XXXXOOOOO..
..XXXXXXXXXX..
..#XXXXXX#XX..
.........XXX..
.........#X#..
..............

Or, you could make a thin rectangle with an area of 3 between 9,7 and 9,5:

..............
.......#XXX#..
.......XXXXX..
..#XXXX#XXXX..
..XXXXXXXXXX..
..#XXXXXXOXX..
.........OXX..
.........OX#..
..............

The largest rectangle you can make in this example using only red and green tiles has area 24. One way to do this is between 9,5 and 2,3:

..............
.......#XXX#..
.......XXXXX..
..OOOOOOOOXX..
..OOOOOOOOXX..
..OOOOOOOOXX..
.........XXX..
.........#X#..
..............

Using two red tiles as opposite corners, what is the largest area of any rectangle you can make using only red and green tiles?
"""
