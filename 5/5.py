with open("input.txt", "r") as f:
    text = f.read().strip()


inst = text.split('] [')

inst[0] = inst[0].replace("[","")

inst[-1] = inst[-1].replace("]","")

result = {0}

check = set()

for press in range(3):
    new_nums = set()
    for item in result:
        if item not in check:
            for i in inst:
                if '*' in i:
                    new_nums.add(item * int(i[-1]))
                if '/' in i:
                    new_nums.add(item // int(i[-1]))
                if '->' in i:
                    new_nums.add(int(str(item).replace(i[0],i[-1])))
                if 'bksp' in i:
                    new_nums.add(item // 10)
                if 'oct' in  i:
                    new_nums.add(int(format(item, 'o')))

                if i.isdigit():
                    new_nums.add(int(str(item)+i))
        check.add(item)

    result.update(new_nums)

print(sum(result))
            
        


