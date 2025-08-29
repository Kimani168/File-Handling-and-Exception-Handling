import os

def process_file_with_error_handling(input_filename):
    """
    Reads a file, modifies its content, and writes the modified version
    to a new file. Includes comprehensive error handling.

    Args:
        input_filename (str): The name of the file to be read.
    """
    output_filename = f"{os.path.splitext(input_filename)[0]}_modified.txt"
    
    try:
        # Check if the input file exists before attempting to open it
        if not os.path.exists(input_filename):
            raise FileNotFoundError(f"The file '{input_filename}' was not found.")

        print(f"Reading from '{input_filename}'...")
        
        # Open the input file for reading
        with open(input_filename, 'r') as file_in:
            content = file_in.read()
            print("File read successfully. Modifying content...")

        # Modify the content (e.g., capitalize all text)
        modified_content = content.upper()

        # Open the output file for writing
        print(f"Writing modified content to '{output_filename}'...")
        with open(output_filename, 'w') as file_out:
            file_out.write(modified_content)
            print("File written successfully!")

    except FileNotFoundError as e:
        # Handle the specific case where the file is not found
        print(f"Error: {e}")
        print("Please ensure the file exists and the filename is spelled correctly.")
    except IOError as e:
        # Handle general I/O errors (e.g., permission denied)
        print(f"An I/O error occurred: {e}")
        print("There was an issue reading or writing the file. Check file permissions.")
    except Exception as e:
        # Catch any other unexpected errors
        print(f"An unexpected error occurred: {e}")
    finally:
        # This block always executes, useful for cleanup
        print("\n--- Process complete. ---")

if __name__ == "__main__":
    # Example usage:
    # 1. Create a dummy file to test the program
    # This block will only run when the script is executed directly
    test_filename = "sample.txt"
    try:
        with open(test_filename, 'w') as f:
            f.write("This is a sample text file.\n")
            f.write("It contains multiple lines to be processed.")
        print(f"Created a test file named '{test_filename}' to demonstrate the program.")
    except IOError as e:
        print(f"Could not create a test file: {e}")
        
    print("\n--- Starting the file processing program. ---")
    
    # Example 1: Successful run with the created file
    process_file_with_error_handling(test_filename)
    
    # Example 2: Demonstrating the error handling with a non-existent file
    print("\n--- Now trying with a file that does not exist. ---")
    process_file_with_error_handling("non_existent_file.txt")

    # Clean up the test file
    try:
        os.remove(test_filename)
    except OSError as e:
        print(f"Could not remove test file: {e}")
