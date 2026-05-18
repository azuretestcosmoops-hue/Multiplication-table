from table_generator import generate_table
from utils import save_to_file

print("===================================")
print("      MULTIPLICATION TABLE")
print("===================================")

number = int(input("Enter a number: "))
limit = int(input("Enter table limit: "))

table_data = generate_table(number, limit)

print("\nGenerated Table:\n")

for line in table_data:
    print(line)

save_option = input("\nSave output to file? (yes/no): ")

if save_option.lower() == "yes":
    save_to_file(table_data)

print("\nProgram Finished")