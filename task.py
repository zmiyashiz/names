# with open("names.txt", "a") as file:
#     file.write("\n26,John,Mark,john.mark@gmail.com")

# with open("names.txt", "r") as file:
#     lines = file.readlines()

# print(lines)

# updated_lines = []

# for line in lines:
#     number,name,surname,gmail = line.strip().split(",")

#     if gmail == "john.harris@gmail.com":
#         updated_lines.append("15,John,Harris,johny.harris@gmail.com")
#     else:
#         updated_lines.append(line)

# print(updated_lines)

# with open("names.txt", "w") as file:
#     file.writelines(updated_lines)

with open("names.txt", "r") as file:
    lines = file.readlines()

with open("names.txt", "w") as file:
    for line in lines:
        if not line.strip() == ("09,Daniel,Moore,daniel.moore@gmail.com"):
            file.write(line)
