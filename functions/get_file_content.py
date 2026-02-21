import os

def get_file_content(working_directory, file_path):
    #validate that file_path is inside working_directory
    working_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    if os.path.commonpath([working_dir_abs, target_file]) != working_dir_abs:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    #validate that target_file exists and is a file
    if not os.path.isfile(target_file):
        return f'Error: "{file_path}" is not a file'
    
    max_read = 10000 # Default max read if config is not available
    #read and return file content (max chars from config.py in root directory)
    try:
        with open(target_file, 'r') as f:
            content = f.read(max_read)
            # If the file is larger than max_read 
            if f.read(1):  # Check if there's more content after reading max_read characters
                 content += f'[...File "{file_path}" truncated at {max_read} characters]'
            return content
    except Exception as e:
        return f'Error: Could not read "{file_path}" - {str(e)}'