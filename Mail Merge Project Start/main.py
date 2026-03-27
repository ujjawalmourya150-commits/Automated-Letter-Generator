PLACEHOLDER = "[name]"
with open("./input/Names/invited_names.txt") as names_file:
    names = names_file.readlines()

with open("./input/Letters/starting_letter.txt") as letters_file:
    letter_content = letters_file.read()
    for name in names:
        stripped_name = name.strip()
        new_letters = letter_content.replace(PLACEHOLDER,stripped_name)
        with open(f"./output/ReadyToSend/letter_for_{stripped_name}.txt",mode="w") as completed_letter:
            completed_letter.write(new_letters)



