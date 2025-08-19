try:
    fileName = input("Enter file Name to open")
    try:
        with open (fileName, "r") as file:
            file.read()


    except FileNotFoundError:
        print(f"the file {fileName} does not exist  Creating a sample file input.txt...")

        with open("input.txt", "w") as file:
            file.write("Hello My Name is Ferdinand\n")
            file.write("I like Python Programming\n")
            file.write("I am a student at Power Learn Project\n")
            file.write("I also Learn Full Stack Web Development\n")
            file.write("I am actively looking for a job\n")
        
    with open("input.txt", "r") as file:
        data = file.read()
    
    word_count = len(data.split())
    output = data.upper()
    
    with open("output.txt", "w") as file:
        file.write(output)
        file.write(f"THe word count is {word_count}")

    print(f"Succesfully Modified data to an output file output.txt from {fileName}")

except Exception as e:
    print(f"An error occured {e}")

        