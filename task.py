with open("names.txt", "a") as file:
    file.write("\n26,John,Mark,john.mark@gmail.com")

with open("names.txt", "r") as file:
    lines = file.readlines()

updated = []

for line in lines:
    number,name,surname,gmail = line.strip().split(",")
    print(name,surname)