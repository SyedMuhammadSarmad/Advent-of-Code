with open("input.txt", "r") as f:
    text = f.read().strip()


inst = text.split('] [')

inst[0] = inst[0].replace("[","")

inst[-1] = inst[-1].replace("]","")

result = {0}

check = set()

while len(check)<len(result):
    new_nums = set()
    for item in result:
        if item not in check:
            for i in inst:
                if '*' in i:
                    val = item * int(i[-1])
                elif '/' in i:
                    val = item // int(i[-1])
                elif '->' in i:
                    val = int(str(item).replace(i[0],i[-1]))
                elif 'bksp' in i:
                    val = item // 10
                elif 'oct' in  i:
                    val = int(format(item, 'o'))

                elif i.isdigit():
                    val = (int(str(item)+i))
                
                if val<=9999:
                    new_nums.add(val)
        check.add(item)

    result.update(new_nums)

print(sum(result))
            
        


