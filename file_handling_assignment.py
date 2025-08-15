def read_modify_file():
    input_filename = input("Enter the filename to read from: ")

    try:
        with open(input_filename, 'r') as infile:
            content = infile.read()
            print("\nFile read successfully.")
    except FileNotFoundError:
        print("Error: The file was not found.")
        return
    except IOError:
        print("Error: The file could not be read.")
        return

    # Modify the content
    modified_content = content.upper()

    # Create a new output filename
    output_filename = f"modified_{input_filename}"

    try:
        with open(output_filename, 'w') as outfile:
            outfile.write(modified_content)
            print(f"\nModified content written to '{output_filename}' successfully.")
    except IOError:
        print("Error: Could not write to the new file.")

# Run the function
read_modify_file()