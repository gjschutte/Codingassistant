import os
import yaml

from google.genai import types

with open("config.yaml", 'r') as config_file:
    config = yaml.safe_load(config_file)
max_file_size = config['parameters']['max_file_size']


def get_file_content(working_directory, file_path):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        print (working_dir_abs)
        print (target_file)
        if os.path.commonpath([working_dir_abs, target_file]) != working_dir_abs:
            return f'Error: cannot read "{file_path}" as it is outside the permitted working directory.'
        if os.path.isdir(target_file):
            return f'Error: "{file_path}" is a directory, not a file.'
        if not os.path.isfile(target_file):
            return f'Error: file "{file_path}" does not exist.'
        truncated = False
        with open(target_file, 'r') as file:
            content = file.read(max_file_size + 1)
            if len(content) > max_file_size:
                truncated = True
                content = content[:max_file_size]
        if truncated:
            content += f'[...File "{file_path}" truncated at {max_file_size} characters]'
        return content
    except Exception as e:
        return f"Error reading file: {e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Retrieves the content (at most {max_file_size} characters) of a specified file within the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to the working directory.",
            ),
        },
        required=["file_path"],
    ),  
)

def main():
    ret_value = get_file_content("calculator", "pkg")
    print(ret_value)

if __name__ == "__main__":
    main()
