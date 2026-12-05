from tabulate import tabulate

data = []

def result(items):
    total_sum = 0

    for x in items:
        total_sum += x[1]

    return total_sum


while True:
    total = input("Enter price or press Enter: ").strip()

    if total == "":
        break

    try:
        v = float(total)

        if v < 0:
            print("Price cannot be negative!")
            continue

    except ValueError:
        print("Error: enter a number only!")
        continue

    name = input("Enter name of your food: ").strip()

    if name == "":
        print("Enter a valid name!")
        continue

    data.append([name, v])


print(tabulate(data, headers=["Food", "Price"], tablefmt="grid"))


