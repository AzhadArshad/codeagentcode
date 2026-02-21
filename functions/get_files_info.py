# functions/get_files_info.py
import os

def get_files_info(working_directory, directory="."):
    """
    Return a string listing files in `directory` relative to `working_directory`.
    Includes file name, size, and is_dir status.
    Any errors return a string starting with 'Error:'.
    """
    try:
        # 1️⃣ Absolute path of working directory
        working_dir_abs = os.path.abspath(working_directory)

        # 2️⃣ Construct target directory path
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

        # 3️⃣ Check if target_dir is inside working_directory
        if os.path.commonpath([working_dir_abs, target_dir]) != working_dir_abs:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        # 4️⃣ Check that target_dir exists and is a directory
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        # 5️⃣ Iterate over items and collect info
        lines = []
        for item in os.listdir(target_dir):
            item_path = os.path.join(target_dir, item)
            lines.append(
                f"- {item}: file_size={os.path.getsize(item_path)} bytes, is_dir={os.path.isdir(item_path)}"
            )

        # 6️⃣ Return as a single string
        return "\n".join(lines)

    except Exception as e:
        # Catch any unexpected errors
        return f"Error: {str(e)}"

    