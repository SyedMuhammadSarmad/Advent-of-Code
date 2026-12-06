with open("input.txt") as f:
  text = [line.strip() for line in f if line.strip()]

# print(text)
total = 0

for barcode in text:
    for p in range(1,len(barcode)+1):
        columns = [None] * p
        valid =True

        for i,ch in enumerate(barcode):
            if ch!="?":
                if columns[i % p] is None:
                    columns[i % p] = ch
                elif columns[i % p] != ch:
                    valid = False
                    break

        if valid:
            total+=p
            break

print(total)

text2 = "".join(text)
# print(text2)

total2 = 0

for p in range(1,len(text2)+1):
        columns = [None] * p
        valid =True

        for i,ch in enumerate(text2):
            if ch!="?":
                if columns[i % p] is None:
                    columns[i % p] = ch
                elif columns[i % p] != ch:
                    valid = False
                    break

        if valid:
            total2+=p
            break

print(total2)
