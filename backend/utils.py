import os

def ensure_directory(path):
    if not os.path.exists(path):
        os.makedirs(path)

def is_supported_file(file_name):
    return file_name.endswith(".pdf") or file_name.endswith(".docx")

def list_files(folder_path):
    return [f for f in os.listdir(folder_path) if is_supported_file(f)]
