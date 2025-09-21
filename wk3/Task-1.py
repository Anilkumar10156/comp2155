filename = input("Enter the filename: ")
with open(filename, "a") as file:
    pass
content = input("Enter the content to append to the file: ")

with open(filename, "a") as file:
    file.write(content + "\n")

print(f"content appended to {filename}.")