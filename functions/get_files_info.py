import os

from utils import check_directory


def get_files_info(working_directory: str, directory: str = ".") -> str:

    try:
        target_dir = check_directory(working_directory, directory)

        if os.path.isdir(target_dir):
            alert: str = ""

            for  file in os.listdir(target_dir):
                full_path = os.path.join(target_dir, file)
                alert += f"  - {file}: file_size={os.path.getsize(full_path)} bytes, is_dir={os.path.isdir(full_path)}\n"

            return alert
        else:
            return  f'   Error: "{directory}" is not a directory'

    except Exception as e:
        return f'Error: {e}'


schema_get_files_info = {
            "type": "function",
            "function": {
                "name": "get_files_info",
                "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "directory": {
                            "type": "string",
                            "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                        },
                    },
                },
            },
        }
