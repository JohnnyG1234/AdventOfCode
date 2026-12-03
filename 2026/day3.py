def OpenFile(filename: str):
    with open("day3data.txt") as file: 
        return file.read()

map = OpenFile("day3data.txt")
#print(map)

for i in range(len(map)):
    for j in range(len(map[0])):
        print(map[i][j])
