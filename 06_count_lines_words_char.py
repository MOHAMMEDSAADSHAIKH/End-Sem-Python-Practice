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


# line_count = 0
# word_count = 0
# char_count = 0

# with open("sample.txt","r") as file:
#     for line in file:
#         line_count += 1 
#         words = line.split()
#         word_count += len(words)
#         char_count += len(line)
# print("Total Lines: ",line_count)
# print("Total Words: ",word_count)
# print("Total Charachters: ",char_count)

# import os 
# line_count = 0
# word_count = 0
# char_count = 0

# s1 = "\nHello Guys!"
# with open("sample.txt","a+") as file:
#     file.write(s1)
#     file.seek(0)
#     for line in file:
#         line_count += 1
#         words = line.split()
#         word_count += len(words)
#         char_count += len(line)
# os.rename("sample.txt", "updated_sample.txt")

# print("Total Lines : ",line_count)
# print("Total Words In Line : ",word_count)
# print("Total Charachters In Line : ",char_count)
# import os 
# line_count = 0
# word_count = 0 
# char_count = 0

# s1 = "\n Old Coding is not for me!"
# with open ("updated_sample.txt","a+") as file:
#     file.write(s1)
#     file.seek(0)
#     for line in file:
#         line_count += 1
#         words = line.split()
#         word_count += len(words)
#         char_count += len(line)
# os.rename("updated_sample.txt","fully_updated_sample_file.txt")
# print("Total Lines: ",line_count)
# print("Total Words: ",word_count)
# print("Total Charachters: ",char_count)


# line_count = 0
# word_count = 0 
# char_count = 0
# with open("fully_updated_sample_file.txt","r") as file:
#     for line in file:
#         line_count += 1 
#         words = line.split()
#         word_count += len(words)
#         char_count += len(line)
# print("Total Lines: ",line_count)
# print("Total Words: ",word_count)
# print("Total Charachters: ",char_count)


# line_count = 0
# word_count = 0
# char_count = 0

# with open("updated_sample.txt","r") as file:
#     for line in file:
#         line_count += 1
#         words = line.split()
#         word_count += len(words)
#         char_count += len(line)
# print("Total Lines : ",line_count)
# print("Total Words : ",word_count)
# print("Total Charachters : ",char_count)

# line_count = 0
# word_count = 0
# char_count = 0

# with open("fully_updated_sample_file.txt","r") as file:
#     for line in file:
#         line_count += 1
#         words = line.split()
#         word_count += len(words)
#         char_count += len(line)

# print("Total Lines: ",line_count)
# print("Total Words: ",word_count)
# print("Total Charachters: ",char_count)


# line_count = 0
# word_count = 0
# char_count = 0

# with open("fully_updated_sample_file.txt","r") as file:
#     for line in file:
#         line_count += 1
#         words = line.split()
#         word_count = len(words)
#         char_count = len(line)
# print("Total Lines : ",line_count)
# print(f"Total Words : {word_count}")
# print("Total Charchters : ",char_count)



line_count = 0
word_count = 0
char_count = 0

with open("updated_sample.txt","r") as file:
    for line in file:
        line_count += 1
        words = line.split()
        word_count = len(words)
        char_count = len(line)
print("Total Lines : ",line_count)
print("Total Words : ",word_count)
print("Total Charachters : ",char_count)