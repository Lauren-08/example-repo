# Open text file dob.txt and read its contents
file_path = 'dob.txt'

with open('dob.txt', 'r') as file:
    lines = file.readlines()

names = []
birthdates = []

# Split each line into name and birthdate, and store them in separate lists
for line in lines:
    line = line.strip()
    if not line:
        continue

# Split the line into name and birthdate
    parts = line.split(maxsplit=1)
    if len(parts) == 2:
        name_part = parts[0]
        rest = parts[1]
        surname_and_date = rest.rsplit(' ', 3)
        if len(surname_and_date) == 4:
            surname = surname_and_date[0]
            birthdate = surname_and_date[1]
            month = surname_and_date[2]
            year = surname_and_date[3]
            full_name = name_part + ' ' + surname
            full_birthdate = f"{birthdate} {month} {year}"
            names.append(full_name)
            birthdates.append(full_birthdate)

# Print the names and birthdates lists
print("Names:")
for name in names:
    print(name)
print()
print("Birthdates:")
for birthdate in birthdates:
    print(birthdate)
