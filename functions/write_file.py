import os

from utils import check_directory

schema_write_file = {
            "type": "function",
            "function": {
                "name": "write_file",
                "description": "Write the response from our LLM to a file if the file does not exist create it",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "directory": {
                            "type": "string",
                            "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                        },
                        "file_path": {
                            "type": "string",
                            "description": "The path to the location of the file which we want to write to"
                        },
                        "content": {
                            "type": "string",
                            "description": "The content we want to write to the file"
                        }
                    },
                    "required": ["file_path", "content"]
                },
            },
        }


def write_file(working_directory: str, file_path: str, content: str) -> str:

    try:
        target_dir = check_directory(working_directory, file_path)

        if os.path.isdir(target_dir):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        with open(target_dir, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error {e}"
