import os

from config import MAX_CHARS
from utils import check_directory

schema_get_file_content = {
            "type": "function",
            "function": {
                "name": "get_file_content",
                "description": "Read a file from a directory and return it's content",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "directory": {
                          "type": "string",
                          "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                        },
                        "file_path": {
                            "type": "string",
                            "description": "Path to the file to read from)",
                        },
                    },
                    "required": ["file_path"]
                },
            },
        }


def get_file_content(working_directory: str, file_path: str) -> str:
    try:

        target_dir = check_directory(working_directory, file_path)

        if not os.path.isfile(target_dir):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_dir, "r") as f:
            content = f.read(MAX_CHARS)

            if f.read(1):
                content += f'[...file "{file_path}" truncated at {MAX_CHARS} characters]'

        return content

    except Exception as e:
        return f"Error: {e}"
