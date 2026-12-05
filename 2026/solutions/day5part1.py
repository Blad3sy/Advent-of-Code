from itertools import product

with open("2026/files/day5input.txt") as file:
    fileLines = file.readlines()

def append(value: str, buttonValue: str):
    if value == "0": return buttonValue
    return value + buttonValue

def multiply(value: str, buttonValue: str):
    return str(int(value) * int(buttonValue))

def divide(value: str, buttonValue: str):
    return str(int(float(value) / float(buttonValue)))

def inlineReplace(value: str, buttonValue1: str, buttonValue2: str):
    return value.replace(buttonValue1, buttonValue2)

def octal(value: str):
    return str(oct(int(value)))[2:]

def bksp(value: str):
    returner = value[:-1]
    if returner == "": return "0"
    return str(int(returner))

buttons = [button.strip("[]") for button in fileLines[0].strip().split(" ")]

currentValue = "0"
buttonPermutations = list(product(buttons, repeat = 1)) + list(product(buttons, repeat = 2)) + list(product(buttons, repeat = 3))
results = set()

for buttonQueue in buttonPermutations:
    for button in buttonQueue:
        if button == "bksp": currentValue = bksp(currentValue)
        elif button == "oct": currentValue = octal(currentValue)
        elif "->" in button: 
            parsedButton = button.split("->")
            currentValue = inlineReplace(currentValue, parsedButton[0], parsedButton[1])
        elif "/" in button: currentValue = divide(currentValue, button[1:])
        elif "*" in button: currentValue = multiply(currentValue, button[1:])
        else: currentValue = append(currentValue, button)

    results.add(int(currentValue))
    currentValue = "0"

print(sum(results))