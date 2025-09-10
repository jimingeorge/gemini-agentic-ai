import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file
from functions.call_function import call_function

def main():
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")

    verbose_flag = False
    if len(sys.argv) < 2:
        print("Please pass me a prompt")
        sys.exit(1)

    if len(sys.argv) == 3 and sys.argv[2] == "--verbose":
        print("Verbose mode is on")
        verbose_flag = True
        
    system_prompt = """
        You are a helpful AI coding agent.

        When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

        - List files and directories
        - Read file contents
        - Write to files
        - Execute Python files

        All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
    """
    prompt = sys.argv[1]

    # used to keep track of the conversation. 
    # Each message is a dict with 'role' and 'content' keys. We start with the user prompt. Add more messages as the conversation goes on.
    messages = [
        types.Content(
            role="user",
            parts=[types.Part(text=prompt)]
        )
    ]
    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_write_file,
            schema_run_python_file
        ]
    )
    client = genai.Client(api_key=api_key)
    config = types.GenerateContentConfig(
        tools=[available_functions],
        system_instruction=system_prompt
    )

    max_iterations = 20

    for i in range(0, max_iterations):
        response = client.models.generate_content(
            model="gemini-2.0-flash-001",
            contents=messages,
            config=config
        )
        
        if response is None or response.usage_metadata is None:
            print("No usage metadata available.")
            return
        
        if verbose_flag:
            print(f"User Prompt: {prompt}")
            print(f"Prompt Tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response Tokens: {response.usage_metadata.candidates_token_count}")

        if response.candidates:
            for candidate in response.candidates:
                if candidate is None:
                    print("Received an empty candidate.")
                    continue
                messages.append(candidate.content)
                
        if response.function_calls:
            for function_call_part in response.function_calls:
                result = call_function(function_call_part, verbose_flag)
                messages.append(result)
        else:
            print(response.text)
            return

main()