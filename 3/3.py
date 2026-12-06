'''
--- Day 3: Foggy Forest ---
The train comes to a stop in a large, misty forest. The Elves are here for petrichor, and they need the highest quality petrichor possible. The best petrichor comes from natural forests, but the Elves are having trouble remembering whether this part of the forest is natural or artificial.

The local afforestation protocols call for trees in artificial forests to be somewhat evenly spaced, causing them to sometimes appear in predictable arrangements. Even if the forest has been left unattended for a while, these predictable arrangements can sometimes still be detected.

That's where you come in. The Elves hand you a map of all of the trees in the area (your puzzle input).

The map is a grid where each position either contains a tree (#) or just ground (.). Your job is to count the number of times that four trees occur exactly at the four corners of a grid-aligned square.

For example, each of these small maps contains one square:

#...#
.....
.....
.....
#...#
.#..#
.....
.....
.#..#
.....
.....
.....
.##..
.##..
.....
#.###
.##.#
##.##
.#.#.
.##.#
These maps each contain two squares:

#..#
.##.
.##.
#..#
#...#
.....
..#.#
.....
#.#.#
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
.##..
.##.#
.....
#.##.
..##.
This map contains 5 squares (four small and one large):

#.#.#
.....
#.#.#
.....
#.#.#
This map contains 30 squares:

#####
#####
#####
#####
#####
Analyze your map of all the trees in the area. How many squares does the map contain?
'''

with open("input.txt") as f:
    text = f.read().splitlines()

count = 0
for r in range(len(text)):
    for c in range(len(text[0])):
        if text[r][c] == '#':
            for d in range(1, min( len(text)-r , len(text[0])-c) ):
                if text[r][c+d] == '#' and text[r+d][c] == '#' and text[r+d][c+d] == '#':#same row different column, different row same column, different row different column
                    count += 1
print(count)


'''
part 2
'''
count2 = 0
l = []
s = set()
for r in range(len(text)):
    for c in range(len(text[0])):
        if text[r][c] == '#':
            l.append((r,c))
            s.add((r,c))

for i in range(len(l)):
    for j in range(len(l)):
        if l[i] == l[j]:
            continue
        r1,c1 = l[i]
        r2,c2 = l[j]
        dr = r2 - r1
        dc = c2 - c1
        if dr >= 0 and dc > 0: #dr == 0 and dc>0 check for non rotated squares
            if (r1 + dc, c1 - dr) in s and (r2 + dc, c2 - dr) in s:
                count2 +=1

print(count2)

        
        



