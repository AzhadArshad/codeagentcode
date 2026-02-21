
import os


def write_file(working_directory, file_path, content):
    #validate that file_path is inside working_directory
    working_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    if os.path.commonpath([working_dir_abs, target_file]) != working_dir_abs:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if os.path.isdir(target_file):
        return f'Error: "{file_path}" is a directory, cannot write to it'
    
    #Make sure that all parent directories of the file_path exist. You can use os.makedirs() with the exist_ok=True argument to create any missing directories. If the necessary directory structure already exists, this will do nothing – which is what we want.
    parent_dir = os.path.dirname(target_file)
    os.makedirs(parent_dir, exist_ok=True)

    #write content to file
    try:
        with open(target_file, 'w') as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}"'
    except Exception as e:
        return f'Error: Could not write to "{file_path}" - {str(e)}'
    
    

