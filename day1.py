def OpenFile(filename: str):
    with open("day1data.txt") as file: 
        return file.read()

ids = OpenFile("day1data.txt")
ids = ids.split("\n")

counts = {}

for id in ids:
    if id not in counts:
        counts[id] = 0
    counts[id] += 1

counts = sorted(counts.items(), key=lambda item: item[1])
product = int(counts[-1][0]) * int(counts[-2][0]) * int(counts[-3][0])
print(product)