import base64
from pathlib import Path

def base64_to_file(base64_path, output_file_path):
    output_file = Path(output_file_path)
    file_extension = output_file.suffix.lower()
    
    try:
        with open(base64_path, "r") as text_file:
            base64_data = text_file.read()
        
        decoded_data = base64.b64decode(base64_data)
        
        # Write the decoded data in appropriate mode
        if file_extension == '.txt':
            with open(output_file_path, "w") as file:
                file.write(decoded_data.decode('utf-8'))
        elif file_extension in ['.pdf', '.docx']:
            with open(output_file_path, "wb") as file:
                file.write(decoded_data)
        else:
            print(f"Unsupported file type: {file_extension}")
            return

        print(f"File decoded and saved as '{output_file_path}'")
    except FileNotFoundError:
        print(f"Error: The file '{base64_path}' was not found.")
    except base64.binascii.Error:
        print("Error: The base64 file is improperly formatted or corrupted.")

if __name__ == "__main__":
    base64_path = input("Enter the path to the base64 text file: ")
    output_file_path = input("Enter the name of the output file (.pdf, .txt, .docx), note that you need to use the same extension as the pre-encoded file: ")
    
    base64_to_file(base64_path, output_file_path)
