# This code is part of the Advent of Code 2025 challenge.
# Day 6: Trash Compactor 

# ///////// CLEANING PUZZLE INPUT /////////
with open("d6_input.txt") as raw_input:
    raw_lists = raw_input.readlines()
strip_lists = [i.strip("\n") for i in raw_lists]
split_lists = [i.split(" ") for i in strip_lists]

for cur_list in split_lists:
    clean_list = [i for i in cur_list if i != ""]
    if split_lists.index(cur_list) == 0:
        formatted_lists = [[] for i in range(len(clean_list))]
    list_idx = 0
    for value in clean_list:
        formatted_lists[list_idx].append(value)
        list_idx += 1
# formatted_lists contains every question in the following format: [["1", "2", "3", "*"], ...]

# ////////////////// PART 1 //////////////////

def question_solver(question_list):
    answer = int(question_list[0])
    if question_list[-1] == "+":
        for i in question_list[1:-1]:
            answer += int(i)
    elif question_list[-1] == "-":
        for i in question_list[1:-1]:
            answer -= int(i)
    elif question_list[-1] == "*":
        for i in question_list[1:-1]:
            answer *= int(i)
    return answer

sum_answer = 0
for question in formatted_lists:
    sum_answer += question_solver(question)
print("PART 1 /// Sum Answer: " + str(sum_answer))

# ////////////////// PART 2 //////////////////

# Replaces all placeholders with "x" in every list
reformat_2_list = []
for lists in split_lists:
    new_list = []
    for i in lists:
        if i == "":
            new_list += list("x")
        else:
            new_list += list(i)
    reformat_2_list.append(new_list)

# list_x_question_lists contains all the questions with x placeholders
list_x_question_lists = []
val_idx = 0
op_list = list(reformat_2_list[-1])
op_list.append("end")
for i in op_list:
    new_question_list = []
    # If the value is an operation, marks the start of a question list
    if i != "x":
        op_string = i
        current_sign = i
    # If not, the string simply has Xs added to it
    else:
        op_string += i
    # If the the next value is a new operation, tie off the question list
    if op_list[val_idx+1] != "x":
        # Take the corresponding values from all other lists
        for cur_list in reformat_2_list[:-1]:
            num_length = len(op_string)
            new_question_list.append(cur_list[(val_idx+1)-num_length:val_idx+1])
        new_question_list.append(current_sign)
        list_x_question_lists.append(new_question_list)
        # For the last value, break the loop
        if op_list[val_idx+1] == "end":
            break
    val_idx += 1

# Reformats an x_question_list into the new form
def question_reformatter(question_list):
    max_string_len = max([len(i) for i in question_list])
    num_lens = reversed(list(range(1, max_string_len+1)))
    reformat_qu_list = [question_list[-1]]
    for unit_place in num_lens:
        num = ""
        nums = [i for i in question_list[0:-1] if len(i) >= unit_place]
        for i in nums:
            num += i[-unit_place]
        strip_num = num.strip("x")
        reformat_qu_list.insert(0, strip_num)
    return reformat_qu_list    

sum_answer = 0
for question in list_x_question_lists:
    sum_answer += question_solver(question_reformatter(question))
print("PART 2 /// Sum Answer After Reformat: " + str(sum_answer))
