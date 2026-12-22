import os
import subprocess


def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:

    try:
        absolute_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(absolute_path, file_path))
        valid_target_dir = os.path.commonpath([absolute_path, target_dir]) == absolute_path

        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_dir]

        if args is not None:
            command.extend(args)

        process = subprocess.run(
            command,
            cwd=absolute_path,
            capture_output=True,
            text=True,
            timeout=30,
            check=False)

        if process.returncode != 0:
            return f'Process exited with code {process.returncode}'

        result = f'STDOUT: {process.stdout if process.stdout.strip() else "No output produced\n"}STDERR: {process.stderr if process.stderr.strip() else "No output produced"}\n'


        return result

    except Exception as e:
        return f"Error: executiong Python file {e}"
