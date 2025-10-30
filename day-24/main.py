with open("my_file.txt",mode="a") as file:
    
    file.write("\nand I am not a terrorist")

with open("new_file.txt", mode="w") as file:
    file.write("I am a terrorist")