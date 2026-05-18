def generate_table(number, limit):
    table = []

    for i in range(1, limit + 1):
        result = number * i
        line = f"{number} x {i} = {result}"
        table.append(line)

    return table