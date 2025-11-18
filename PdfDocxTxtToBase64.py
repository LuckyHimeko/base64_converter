import base64
from pathlib import Path

def file_to_base64(input_path, output_path):
    input_file = Path(input_path)
    file_extension = input_file.suffix.lower()
    
    try:
        # Read file in appropriate mode based on extension
        if file_extension == '.txt':
            with open(input_path, "r") as file:
                file_data = file.read().encode('utf-8')
        elif file_extension in ['.pdf', '.docx']:
            with open(input_path, "rb") as file:
                file_data = file.read()
        else:
            print(f"Unsupported file type: {file_extension}")
            return
        
        # Encode to base64
        encoded_string = base64.b64encode(file_data).decode('utf-8')
        
        # Write to output file
        with open(output_path, "w") as text_file:
            text_file.write(encoded_string)
        
        print(f"Base64 encoding written to '{output_path}'")
    except FileNotFoundError:
        print(f"Error: The file '{input_path}' was not found.")

if __name__ == "__main__":
    input_path = input("Enter the path to the input file (.pdf, .txt, .docx): ")
    output_path = input("Enter the name of the output base64 text file: ")
    
    file_to_base64(input_path, output_path)
