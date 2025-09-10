import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    print(f"Running {file_path} in {working_directory} with args {args}")
    # code to check if directory is under working_directory
    abs_working_directory = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    

    if not abs_file_path.startswith(abs_working_directory):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(abs_file_path):
        return f'Error: File "{file_path}" not found.'
    
    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        output = subprocess.run(["python3", file_path] + args, cwd=abs_working_directory, timeout=30, capture_output=True)

        if output.stdout is None:
            return "No output produced."
        
        return f'STDOUT::\n{output.stdout}\nSTDERR:\n{output.stderr}'
    except Exception as e:
        if isinstance(e, subprocess.TimeoutExpired):
            return "Error: execution timed out"
        elif hasattr(e, 'returncode') and e.returncode != 0:
            return f"Error:Process exited with code {e.returncode}"
        else:
            return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file in the specified working directory with optional arguments.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional list of arguments to pass to the Python script.",
                items=types.Schema(type=types.Type.STRING),
            ),
        },
    ),
)