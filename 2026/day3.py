def OpenFile(filename: str):
    with open("day3data.txt") as file: 
        return file.read()

map = OpenFile("day3data.txt")
#print(map)

for i in range(len(map)):
    for j in range(len(map[0])):
        if map[i][j] == "#":
            counter = 1
            found = false
            for k in range(j, len(map[j])):
                if map[i][k] != "#":
                    counter += 1
                else:
                    found = true
                    break
            if found:
                print("check down?")


#same row or same column