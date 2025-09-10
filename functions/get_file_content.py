import os
from config import MAX_CHAR
from google.genai import types

def get_file_content(working_directory, file_path):
    # code to check if file_path is under working_directory
    abs_working_directory = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    
    # print(f"Absolute Working Directory: {abs_working_directory}")
    # print(f"Absolute Target Directory: {abs_directory}")

    if not abs_file_path.startswith(abs_working_directory):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(abs_file_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    # read the file content, up to MAX_CHAR characters
    file_content_string = ""
    try:
        with open(abs_file_path, "r") as f:
            file_content_string = f.read(MAX_CHAR)
            if len(file_content_string) >= MAX_CHAR:
                file_content_string += ( 
                    f'[...File "{file_path}" truncated at 10000 characters]'
                    )
        return file_content_string
    except Exception as e:
        return f'Error reading file "{file_path}": {str(e)}'
    
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the content of the specified file as string, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to read, relative to the working directory.",
            ),
        },
    ),
)
