from pathlib import Path

def find_files_pathlib(target_dir, target_name):
    path = Path(target_dir)
    # rglob performs a recursive search across all subdirectories
    matches = list(path.rglob(target_name))
    return matches

# Example usage:
# Adjust the starting path and target name as needed
search_results = find_files_pathlib("C:/Users/isido/Music", "folder.jpg")
for match in search_results:
    print(match)