x = []
try:
    while True:
        x.append(float(input("Type in a number: ")))
except ValueError:
    print(f"The mean average is {sum(x)/len(x)}")