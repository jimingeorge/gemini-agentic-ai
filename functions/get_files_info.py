import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    # os.path.join(working_directory, directory)
    # print(f"Working Directory: {working_directory}")
    # print(f"Target Directory: {directory}")

    # code to check if directory is under working_directory
    abs_working_directory = os.path.abspath(working_directory)
    abs_directory = os.path.abspath(os.path.join(working_directory, directory))
    
    # print(f"Absolute Working Directory: {abs_working_directory}")
    # print(f"Absolute Target Directory: {abs_directory}")

    if not abs_directory.startswith(abs_working_directory):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    is_dir = os.path.isdir(abs_directory)
    if not is_dir:
        return f'Error: "{directory}" is not a directory'
    
    contents = os.listdir(abs_directory)

    final_response = ""
    for content in contents:
        is_content_dir = os.path.isdir(os.path.join(abs_directory, content))
        # print(f"Content: {content}, Is Directory: {is_content_dir}")
        # print(f"{content}: file_size={os.path.getsize(os.path.join(abs_directory, content))}, is_dir={is_content_dir}")
        final_response += f"- {content}: file_size={os.path.getsize(os.path.join(abs_directory, content))}, is_dir={is_content_dir}\n"
    return final_response

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
# if __name__ == "__main__":
#     # Example usage
#     working_directory = "."
#     directory = "functions"
#     get_files_info(working_directory, directory)