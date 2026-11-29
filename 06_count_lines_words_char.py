# line_count = 0
# word_count = 0
# char_count = 0

# with open("sample.txt", "r") as file:
#     for line in file:
#         line_count += 1
#         words = line.split()
#         word_count += len(words)
#         char_count += len(line)

# print("Total Lines:", line_count)
# print("Total Words:", word_count)
# print("Total Characters:", char_count)


line_count = 0
word_count = 0
char_count = 0

with open("sample.txt","r") as file:
    for line in file:
        line_count += 1 
        words = line.split()
        word_count += len(words)
        char_count += len(line)
print("Total Lines: ",line_count)
print("Total Words: ",word_count)
print("Total Charachters: ",char_count)