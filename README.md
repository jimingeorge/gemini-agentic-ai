# AI Coding Agent

This project is a powerful and flexible AI coding agent that leverages the Gemini API to interact with a local filesystem. It's designed to understand natural language prompts and translate them into file system operations, allowing you to perform a variety of coding and development tasks.

## Key Features

- **Natural Language Interaction:** Communicate with the agent using plain English prompts.
- **File System Operations:** The agent can list, read, and write files within a designated workspace.
- **Code Execution:** Execute Python scripts directly from the agent.
- **Secure Workspace:** All file operations are sandboxed to a specific directory (`/calculator` in this project) to prevent unintended changes to your system.
- **Extensible Functionality:** The agent's capabilities can be extended by adding new functions to the `functions` directory.

## Getting Started

### Prerequisites

- Python 3.7+
- An API key for the Gemini API.

### Installation

1. **Clone the repository:**

   ```bash
   git clone https://github.com/your-username/ai-coding-agent.git
   cd ai-coding-agent
   ```

2. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your API key:**
   - Create a `.env` file in the root of the project.
   - Add the following line to the `.env` file:
     ```
     GEMINI_API_KEY=your-gemini-api-key
     ```

## Usage

To use the agent, run the `main.py` script with a prompt as a command-line argument:

```bash
python main.py "Your prompt here"
```

For example:

```bash
python main.py "List all the files in the current directory"
```

You can also enable verbose mode to see more details about the agent's operations:

```bash
python main.py "Your prompt here" --verbose
```

## Available Functions

The agent can perform the following functions:

- `get_files_info(directory)`: Lists the files and directories within a specified directory.
- `get_file_content(file_path)`: Reads the contents of a file.
- `write_file(file_path, content)`: Writes content to a file, creating the file if it doesn't exist or overwriting it if it does.
- `run_python_file(file_path, args)`: Executes a Python script with optional arguments.

## The `calculator` Dummy App

The `/calculator` directory contains a simple command-line calculator application. This serves as a safe and isolated environment for the AI agent to work in. You can use it to test the agent's ability to:

- Understand existing code.
- Add new features.
- Fix bugs.
- Refactor code.
