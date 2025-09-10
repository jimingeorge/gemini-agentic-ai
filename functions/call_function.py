from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.write_file import write_file
from functions.run_python_file import run_python_file
from google.genai import types

def call_function(function_call_part, verbose=False):
    function_name = function_call_part.name
    arguments = function_call_part.args

    working_directory= "calculator"

    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")

    def type_return(function_name, result, is_error=False):
        if is_error:
            return types.Content(
                role="error",
                parts=[
                    types.Part.from_function_response(
                        name=function_name,
                        response={"error": f"Unknown function: {function_name}"},
                    )
                ],
            )
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"result": result},
                )
            ],
        )
    if function_name == "get_files_info":
        response = get_files_info(working_directory, **arguments)
        return type_return(function_name, response)
    if function_name == "get_file_content":
        response = get_file_content(working_directory, **arguments)
        return type_return(function_name, response)
    if function_name == "write_file":
        response = write_file(working_directory, **arguments)
        return type_return(function_name, response)
    if function_name == "run_python_file":
        response = run_python_file(working_directory, arguments.get("file_path"), arguments.get("args", []))
        return type_return(function_name, response)
    
    return type_return(function_name, response, True)