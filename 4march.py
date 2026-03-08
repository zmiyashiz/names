# print(file.read())

#Updating

#1

# with open ("data.txt", "a") as file:
#     file.write("Bob, 24\n")
#     file.write("Rob, 21\n")
#     file.write("Zed, 32\n")

# #2

# with open("data.txt","r") as file:
#     lines=file.readlines()

# print(lines)

# updated_lines = [] #new lines will be added her

# for line in lines:
#     name, age = line.strip().split(",")  #name, age = line.strip().split(",") for stripping and splitting!
#     print(name, age)
 
#     if name == "Rob":
#         updated_lines.append("Robert, 21\n")
#     else:
#         updated_lines.append(line)
# print(updated_lines)   

# with open("students.txt", "w") as file:
#     file.writelines(updated_lines)    #file.writelines for lists type of datas


# #3 DELETE

# with open("data.txt", "r") as file:
#     lines=file.readlines()
    
# with open("data.txt", "w") as file:
#     for line in lines:
#         if not line.strip() == ("Zed"):
#             file.write(line)



#Task

# with open("names.txt", "a") as file:
#     file.write("26,John,Mark,john.mark@gmail.com\n")


# with open("names.txt", "r") as file:
#     lines=file.readlines()

# updated=[]

# for line in lines:
#     number, name , surname, gmail = line.strip().split(",")
#     print(number, name , surname, gmail )