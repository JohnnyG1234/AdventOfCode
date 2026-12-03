def OpenFile():
    with open("./day1data.txt") as file: 
        return file.read()

# 0 - 99
pattern = OpenFile()
pattern = pattern.split("\n")
#print(pattern)

current_num = 50
password = 0 

for i in pattern:
    if i[0] == "L":
        current_num -= int(i[1:])
    else:
        current_num += int(i[1:])
    
    div = abs(int(current_num / 100))
    current_num = current_num % 100
    
    password += div
        

    if current_num == 0:
        password += 1
    
    print("--------------------------------------------------")
    print(f"current_num = {current_num}")
    print(f"password = {password}")
    print(f"div = {div}")
    print("--------------------------------------------------")

print(password)