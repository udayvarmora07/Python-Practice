import os

def list_files_in_directory(folder_path):
    try:
        files = os.listdir(folder_path)
        return files, None
    except "FileNotFoundError":
        return None, "File not found"
    except "PermissionError":
        return None, "file permission error"

def main():
    folder_paths = input("enter a list of folder paths separated by spaces: ").split(" ")
    
    for folder_path in folder_paths:
        files, error_message = list_files_in_directory(folder_path)
        
        if files:
            print(f"Files in {folder_path}")
            for file in files:
                print(file)
        else:
            print(f"Error in {folder_path}: {error_message}")

if __name__ == "__main__":
    main()