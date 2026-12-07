#!/usr/bin/env python3

def load_data(filename: str) -> list:
    data = []
    with open(filename, "r") as f:
        for line in f:
            data.append(line.rstrip())
    return data


def find_connections(data: list) -> dict:
    connections = {}
    for line in data:
        first, last = line.split('-')
        first = int(first)
        for num in last.split(','):
            num = int(num)
            if first not in connections:
                connections[first] = set()
            if num not in connections:
                connections[num] = set()
            connections[first].add(num)
            connections[num].add(first)
    return connections


def find_corners(connections: dict) -> list:
    corners = []
    for connection in connections:
        if len(connections[connection]) == 2:
            corners.append(connection)
    return corners


def make_grid(connections: dict, corners: list) -> list:
    side_len = int(len(connections) ** .5)
    grid = [[0] * side_len for _ in range(side_len)]

    #find first row
    grid[0][0] = corners[0]
    grid[0][1] = next(iter(connections[corners[0]]))
    for x in range(2, side_len):
        for connection in connections[grid[0][x-1]]:
            if len(connections[connection]) == 4 or connection == grid[0][x-2]:
                continue
            grid[0][x] = connection

    grid[1][0] = next(iter(connections[corners[0]] - set([grid[0][1]])))

    for y in range(1, len(grid)):
        if y != 1:
            for connection in connections[grid[y-1][0]]:
                if len(connections[connection]) != 4 and connection != grid[y-2][0]:
                    grid[y][0] = connection
                    break

        for x in range(1, len(grid)):
            grid[y][x] = next(iter(connections[grid[y-1][x]] & connections[grid[y][x-1]] - set([grid[y-1][x-1]])))
            
    return grid


if __name__ == "__main__":
    data = load_data("06.data")

    connections = find_connections(data)

    corners = find_corners(connections)

    grid = make_grid(connections, corners)

    mid = len(grid) // 2

    print(grid[mid][mid])


"""
--- Day 6: Obscured Airfield ---

Visibility from the storms is so bad that you don't even notice the towering control tower until you're almost right next to it. Although there haven't been any planes in or out recently, an entire delivery of pixie dust is still here from one of the last planes that made it in. Since it's not a very safe substance to handle, the Elves shoo you away while they transfer it to the train.

Because no planes are flying, the airfield staff are taking this opportunity to install a completely new airfield lighting system. The lighting system is a large, square grid of lights; each light is connected to the orthogonally (not diagonally) adjacent lights by wires.

There's just one problem: the lighting system is currently all tangled up, and the Elves are having trouble untangling it. Fortunately, it comes with an instruction manual (your puzzle input) which describes which lights are connected to which other lights.

For example, suppose you had the following instruction manual:

7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3

Each line of text contains the ID of a light, a dash, and then a comma-separated list of other light IDs that the first light is connected to. So, the line 7-8 means "light 7 is connected to light 8", while the line 5-7,6,2 means "light 5 is connected to light 7, light 6, and light 2" (but says nothing about whether lights 7, 6, or 2 are connected with each other). Connections aren't directional; 1-2 means the same thing as 2-1.

Visually, the above example unfolds into the following shape:

4--9--2
|  |  |
1--6--5
|  |  |
3--8--7

To begin, the Elves would like to know the ID of the light which is exactly in the middle of the grid. In the above example, the ID of the light in the middle of the grid is 6.

Analyze the wire connections described in the instruction manual. What is the ID of the light which is exactly in the middle of the grid?
"""
