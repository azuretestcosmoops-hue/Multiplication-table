def save_to_file(data):
    with open("output.txt", "w") as file:
        for line in data:
            file.write(line + "\n")

    print("\nOutput saved to output.txt")