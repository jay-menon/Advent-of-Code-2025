# This code is part of the Advent of Code 2025 challenge.
# Day 7: Laboratories

# ///////// CLEANING PUZZLE INPUT /////////
with open("d7_input.txt") as raw_input:
    read_input = raw_input.readlines()
clean_laser_map = [i.strip("\n") for i in read_input]

col_list = list(map(list, zip(*clean_laser_map)))

# ////////////////// PART 1 //////////////////
current_beams = [[0, clean_laser_map[0].index("S")]]
split_count = 0
for row in clean_laser_map[1:]:
    new_current_beams = []
    for pos in current_beams:
        new_pos_list = [[pos[0]+1, pos[1]]]
        if clean_laser_map[new_pos_list[0][0]][new_pos_list[0][1]] == "^":
            new_pos_list = [[pos[0]+1, pos[1]-1], [pos[0]+1, pos[1]+1]]
            split_count += 1
        for new_pot_pos in new_pos_list:
            if new_pot_pos not in new_current_beams:
                new_current_beams.append(new_pot_pos)
    current_beams = new_current_beams
print("PART 1 /// No. laser splits: " + str(split_count))

# ////////////////// PART 2 //////////////////

def connected_splitters(splitter_pos, col_list):
    test_list_0 = col_list[splitter_pos[1]-1][splitter_pos[0]:]
    test_list_1 = col_list[splitter_pos[1]+1][splitter_pos[0]:]
    next_splitter_pos_list = []
    if "^" in test_list_0:
        next_splitter_pos_list.append([splitter_pos[0] + test_list_0.index("^"), splitter_pos[1]-1])
    if "^" in test_list_1:
        next_splitter_pos_list.append([splitter_pos[0] + test_list_1.index("^"), splitter_pos[1]+1])
    return next_splitter_pos_list

# gen_list = [[1, [12,20]], [2, [12,20]]], for example
def combine_duplicates(gen_list):
    no_dupe_list = []
    added_list = []
    for item in gen_list:
        if item[1] not in added_list:
            added_list.append(item[1])
            no_dupe_list.append(item)
        else:
            no_dupe_list[added_list.index(item[1])][0] += item[0]
    return no_dupe_list

splitter_pos_list = []
for i in range(len(clean_laser_map)):
    if "^" in clean_laser_map[i]:
        splitters = [i, [a[0] for a in list(enumerate(clean_laser_map[i])) if a[1] == "^"]]
        splitter_pos_list.append(splitters)

splitter_dict = {}
for row in splitter_pos_list:
    for pos in row[1]:
        splitter_dict[str([row[0], pos])] = connected_splitters([row[0], pos], col_list)

start_splitter = [splitter_pos_list[0][0], splitter_pos_list[0][1][0]]

# Gen or Generation represents a line of splitters
# Num of branches for a generation is counted AFTER the splitting has taken place for that line
cur_gen = [[1, start_splitter]]
branches = 2
gen = 0
while cur_gen != []:
    next_gen = []
    all_to_splitter = True
    for splitter in cur_gen:
        new_splitters = splitter_dict[str(splitter[1])]
        for new_splitter in new_splitters:
            next_gen += [[splitter[0], new_splitter]]
            branches += splitter[0]
    next_gen = combine_duplicates(next_gen)
    cur_gen = next_gen
    gen += 1
print("PART 2 /// No. pathways: " + str(branches))

