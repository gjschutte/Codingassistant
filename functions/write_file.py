import os

from google.genai import types

from functions.get_file_content import get_file_content

def write_file(working_directory, file_path, content):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        print (working_dir_abs)
        print (target_file)
        if os.path.commonpath([working_dir_abs, target_file]) != working_dir_abs:
            return f'Error: cannot write "{file_path}" as it is outside the permitted working directory.'
        if os.path.isdir(target_file):
            return f'Error: "{file_path}" is a directory, not a file.'
        os.makedirs(os.path.dirname(target_file), exist_ok=True)
        with open(target_file, 'w') as file:
            file.write(content)
        return (f'Successfully wrote to file: "{file_path}" ({len(content)}) characters written.')
    except Exception as e:
        return f"Error writing to file: {e}"
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes text content to a specified file within the working directory (overwriting if the file exists)",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write, relative to the working directory."
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The text content to write to the file."
            ),
        },
        required=["file_path", "content"],
    ),
)