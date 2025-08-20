import os

def process_file(filename, output_file="output.txt"):
    try:
        # If the file does not exist, create it with sample content
        if not os.path.exists(filename):
            with open(filename, "w") as f:
                f.write("This is the first line.\n")
                f.write("Here is the second line.\n")
                f.write("Python file handling is fun.\n")
                f.write("Error handling makes programs safe.\n")
                f.write("This is the fifth line.\n")
            print(f"File '{filename}' did not exist, so it was created with sample text.")

        # Read the file
        with open(filename, "r") as infile:
            content = infile.read()

        # Modify content (convert to uppercase)
        modified_content = content.upper()

        # Write modified content to new file
        with open(output_file, "w") as outfile:
            outfile.write(modified_content)

        print(f"Success! The file '{filename}' was processed and saved as '{output_file}'.")

    except PermissionError:
        print(f"Error: You don't have permission to read '{filename}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


# --- Main Program ---
filename = input("Enter the filename to read: ")
process_file(filename)
