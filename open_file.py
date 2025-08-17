# Simple file reader for input.txt
try:
    with open('input.txt', 'r') as file:
        content = file.read()
    print("File contents:")
    print("--------------")
    print(content)
    print("--------------")
    print(f"Successfully read {len(content.splitlines())} lines")
except FileNotFoundError:
    print("Error: input.txt not found in the current directory")
except Exception as e:
    print(f"An error occurred: {e}")

    # This will modify the file and save it as modified.txt
input_filename = "input.txt"
output_filename = "modified.txt"

try:
    # Read the input file
    with open(input_filename, 'r') as input_file:
        content = input_file.read()
    
    # Modify the content (convert to uppercase)
    modified_content = content.upper()
    
    # Write to the output file
    with open(output_filename, 'w') as output_file:
        output_file.write(modified_content)
    
    print(f"File modified successfully!")
    print(f"Original content size: {len(content)} characters")
    print(f"Modified file saved as: {output_filename}")

except FileNotFoundError:
    print(f"Error: The file '{input_filename}' was not found.")
    print("Please make sure the file exists in the same directory.")
except Exception as e:
    print(f"An error occurred: {e}")
    