import os

from config import MAX_CHARS
from utils import check_directory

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
