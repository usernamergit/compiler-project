print("Heyo")
boiler = []
with open("boiler.s", "r") as file:
    for line in file:
        boiler.append(line)

test = []
with open("test.txt", "r") as file:
    for line in file:
        test.append(line)


print(test)

special = {"=", "+", "-", "if", el}

varIndex = {}

for line in test:
    parts = line.split(' ')

    index = 0
    