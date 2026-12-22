import os

from utils import check_directory

def write_file(working_directory: str, file_path: str, content: str) -> str:

    try:
        target_dir = check_directory(working_directory, file_path)

        with open(target_dir, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error {e}"
