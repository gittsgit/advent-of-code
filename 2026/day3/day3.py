# Create list of positions where # appears in each row 
# For each row i 
#   For each row j
#       Create list of intersecting positions
#           

import math
import os
from pathlib import Path

script_dir = Path(__file__).parent

# THIS COUNTS RECTANGLES
def count_rectangles(input):
    '''
    Input format: list of strings
    '''

    n = len(input[0])

    squares = 0

    trees = []

    for row in input:

        row_trees = set()

        # Go through each character in row 
        for i in range(n):
            if row[i] == '#':
                row_trees.add(i)

        trees.append(row_trees)

    for i in range(len(trees)):
        for j in range(i+1, len(trees)):

            r1 = trees[i]
            r2 = trees[j]

            corners = r1 & r2

            squares += math.comb(len(corners), 2) 

    return squares

def count_squares(map):
    '''
    Input format: list of strings
    '''

    squares = 0

    n = len(map[0])

    # Iterate through rows
    for i in range(n): 
        for j in range(n):
            if map[i][j] == '#':
                for k in range(1,min(n-i,n-j)):
                    if (map[i+k][j+k] == '#'
                            and map[i+k][j] == '#'
                            and map[i][j+k] == '#'):
                        squares += 1

    return squares
                 


def part1_tests():

    folder = Path('C:/Users/leann/OneDrive/Documents/GitHub/advent-of-code/2026/day3/tests')

    for filename in folder.iterdir():
        with open(filename,'r') as file:
            test = file.read().splitlines()

        num_squares = count_squares(test)
        print(f'{Path(filename).name}: {num_squares} square(s)')

def part1():
    filename = script_dir / 'day3_input.txt'

    with open(filename, 'r') as file:
        map = file.read().splitlines()

    num_squares = count_squares(map)
    print(num_squares)

part1()