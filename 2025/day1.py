def OpenFile():
    with open("./day1data.txt") as file: 
        return file.read()

# 0 - 99
pattern = OpenFile()
pattern = pattern.split("\n")
print(pattern)
