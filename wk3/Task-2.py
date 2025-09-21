filename = input("Enter the filename to read: ")

try:
    with open(filename, "r") as file:
        contents = file.read()
        print(f"content appended to {filename}:\n{contents}")

except FileNotFoundError:
    print(f"error: The file '{filename}' is not found.")