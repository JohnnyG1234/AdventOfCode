def OpenFile():
    with open("./day1data.txt") as file: 
        return file.read()

def part_1():
    codes = OpenFile()
    codes = codes.split("\n")
    #print(codes)

    sum = 0
    for code in codes:
        code_length = len(code)
        r_val = 0
        l_val = 0
        for i in range(code_length):
            if code[i].isdigit():
                r_val = code[i]
                #print(r_val)
                break
        
        for k in range(code_length-1, -1, -1):
            if code[k].isdigit():
                l_val = code[k]
                #print(l_val)
                break

        sum += int(str(r_val)+str(l_val))
        #print(int(str(r_val)+str(l_val)))
        #print(sum)
        #print("-------------")
    
    print(sum)


part_1()