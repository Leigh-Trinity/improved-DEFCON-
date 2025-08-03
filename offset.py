def find_offset(pattern, substring):
    position = pattern.find(substring)
    if position == -1:
        return None
    return position

if __name__ == "__main__":
    full_pattern = input("Enter the full pattern: ")
    search_substring = input("Enter the substring to find: ")

    offset = find_offset(full_pattern, search_substring)
    if offset is not None:
        print(f"Substring found at offset: {offset}")
    else:
        print("Substring not found in the pattern.")
