name = "Python"

print(f"Left aligned:  |{name:-<16}|")
print(f"Right aligned: |{name:->16}|")
print(f"Center aligned:|{name:*^16}|")

print("|{:>16}|".format("right"))
print("|{:<16}|".format("left"))
print("|{:^16}|".format("center"))

