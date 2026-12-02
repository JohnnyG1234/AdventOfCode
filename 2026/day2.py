def OpenFile():
    with open("./day2data.txt") as file: 
        return file.read()

pattern = {"r":1, "o":2, "y":3, "g":4, "b":5, "v":6}
program = OpenFile()
sorter = list('rvbgyo')
program = sorted(program, key=lambda waypoint: sorter.index(waypoint))
print(program)

current_pos = "r"
total_distance = 0
for c in program:
    if pattern[c] > pattern[current_pos]:
        total_distance += pattern[c] - pattern[current_pos]
    elif pattern[c] < pattern[current_pos]:
        total_distance += 6 - pattern[current_pos] + pattern[c]
    else:
        total_distance += 6
    current_pos = c

print(total_distance)