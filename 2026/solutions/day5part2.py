with open("2026/files/day5input.txt") as file:
    fileLines = file.readlines()

def append(value: str, buttonValue: str):
    returner = value + buttonValue
    if value == "0": return buttonValue
    if len(returner) >= 5: return value
    return returner

def multiply(value: str, buttonValue: str):
    returner = str(int(value) * int(buttonValue))
    if len(returner) >= 5: return value
    return returner

def divide(value: str, buttonValue: str):
    returner = str(int(float(value) / float(buttonValue)))
    if len(returner) >= 5: return value
    return returner

def inlineReplace(value: str, buttonValue1: str, buttonValue2: str):
    returner = value.replace(buttonValue1, buttonValue2)
    if len(returner) >= 5: return value
    return returner

def octal(value: str):
    returner = str(oct(int(value)))[2:]
    if len(returner) >= 5: return value
    return returner

def bksp(value: str):
    returner = value[:-1]
    if returner == "": return "0"
    if len(returner) >= 5: return value
    return str(int(returner))

def pressButton(value, button):
    if button == "bksp": return bksp(value)
    elif button == "oct": return octal(value)
    elif "->" in button: 
        parsedButton = button.split("->")
        return inlineReplace(value, parsedButton[0], parsedButton[1])
    elif "/" in button: return divide(value, button[1:])
    elif "*" in button: return multiply(value, button[1:])
    else: return append(value, button)

buttons = [button.strip("[]") for button in fileLines[0].strip().split(" ")]

results = ["0"]
sameLength = False
while not sameLength:
    sameLength = True
    for i in range(len(results)):
        for button in buttons:
            newValue = pressButton(results[i], button)
            if newValue not in results:
                results.append(newValue)
                sameLength = False
    
results = [int(result) for result in results]
print(sum(results))