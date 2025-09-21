class color:
    def __init__(self, name, Hex_code):
        self.name = name
        self.Hex_code = Hex_code

    def __str__(self):
        return f"Color(name='{self.name}', Hex_code='{self.Hex_code}')"

my_color = color("pink", "#FFC0CB")
print(f"Color Name: {my_color.name}")
print(f"Hex Code: {my_color.Hex_code}")

print("Summary=", my_color)