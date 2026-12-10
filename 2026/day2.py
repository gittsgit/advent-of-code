#  --- DAY 2: Fulminating Farmland ---

waypoints = dict(zip('roygbv', range(6)))

def find_distance(start, stop):
    """Finds distance between waypoints."""

    dist = (waypoints[stop] - (waypoints[start]+1)) % 6 + 1

    return dist 

def program_distance(program, print_steps=False):
    """Finds total distance robot moves for given program."""

    current_position = 'r'
    total_dist = 0

    for point in program:

        dist = find_distance(current_position, point)
        total_dist += dist

        if print_steps:
            print(f'{current_position} to {point}: {dist} \
                  | Total distance: {total_dist}')

        current_position = point 

    return total_dist 

### Tests

def part_1_tests(): 

    tests = ['roygbv', 'vbgyor', 'vvvvvv']

    for test in tests:
        dist = program_distance(test)
        print(f'Program: {test} | Distance: {dist}')


filename = 'day2_input.txt'

with open(filename, 'r') as file:
    program = file.read()

### PART ONE

def part_1():
    
    print(program_distance(program))

### PART TWO

def rearrange(program, start='r'):
    '''
    Returns a rearrangement of the given program which results in
    maximum distance travelled.
    '''

    roygbv = 'roygbvroygbv'
    idx = roygbv.find(start)
    sort_order = roygbv[idx+1:idx+7]

    new_program = ''.join(
        sorted(
            program, 
            key=lambda x: sort_order.find(x),
            reverse=True)
        )

    return(new_program)

def part_2_tests():

    tests = ['vrvbvg', 'groovyyoyo', 'roygbvroygbvroygbv']
    for test in tests:
        rearranged_test = rearrange(test)
        dist = program_distance(rearranged_test)

        print(f'{test} -> {rearranged_test} | Distance = {dist}')

def part_2():

    rearranged_program = rearrange(program)

    print(f'Part 2 answer: {program_distance(rearranged_program)}')

part_2()