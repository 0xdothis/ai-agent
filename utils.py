import os

def generate_content(client, messages):

    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages
    )

    return response


def check_directory(working_directory: str, file_path: str) -> str:

    absolute_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(absolute_path, file_path))
    valid_target_dir = os.path.commonpath([absolute_path, target_dir]) == absolute_path
    parent_dir = os.path.dirname(target_dir)

    if not valid_target_dir:
        print(f"FILE_PATH {file_path}")
        return f'Error: Cannot read file "{file_path}" as it is outside the permitted working directory'

    if parent_dir:
        os.makedirs(parent_dir, exist_ok=True)

    if os.path.isdir(target_dir):
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    return target_dir
