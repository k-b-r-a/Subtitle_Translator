
def read_dialogue(file):
    """
    Reads and processes a single line from an subtitle file.
    Args:
        file (file object): A file object opened in read mode, representing the subtitle file.
    Returns:
        tuple:
            - list: A list of strings representing the processed line. If the line contains more than 10 elements,
              the elements from index 9 onwards are concatenated into a single string and stored at index 9.
            - bool: A boolean indicating whether the end of the file has been reached (True if no more lines to read).
    Notes:
        - The function assumes that the input file follows the subtitle format.
        - If the line has fewer than 10 elements, it is returned as-is.
        - If the file is empty or the end of the file is reached, the function returns an empty list and True.
    """
    line = file.readline()
    is_finished = False
    line_sum = ""
    if line:
        line = line.rstrip("\n")
        line = line.split(",")
        if len(line) > 10:
            for i in range(9, len(line)):
                line_sum += line[i]
            for i in range(len(line)-1, 9, -1):
                line.pop(i)
            line[9] = line_sum

    elif not line:
        is_finished = True
    return line, is_finished


def dialogue(file, file_trasnlate):
    """
    Processes subtitle files to extract and save dialogue-related content.

    This function reads through the lines of a subtitle file (`file`) until it
    reaches the "[Events]" section, which marks the start of the dialogue content.
    It writes each line it processes to another file (`file_trasnlate`) and
    returns the number of lines remaining after the "[Events]" section.

    Args:
        file (file object): The input subtitle file to be processed. It should
            be opened in read mode.
        file_trasnlate (file object): The output file where processed lines
            will be saved. It should be opened in write mode.

    Returns:
        int: The number of lines remaining in the input file after the "[Events]"
            section has been processed.

    Raises:
        ValueError: If the "[Events]" section is not found in the input file.
    """
    total_lines = len(file.readlines())
    file.seek(0)
    STRAT_DIALOGUE = "[Events]"
    line = file.readline().strip("\n")
    save_data(file_trasnlate, line)
    count = 2
    while not STRAT_DIALOGUE in line:
        line = file.readline().strip("\n")
        save_data(file_trasnlate, line)
        count += 1
    line = file.readline().strip("\n")
    save_data(file_trasnlate, line)
    return (total_lines-count)


def save_data(file, str):
    """
    Writes a string followed by a newline character to the given file.

    Args:
        file (io.TextIOWrapper): The file object to write to. It must be opened in write or append mode.
        str (str): The string to write to the file.

    Returns:
        None
    """
    line = f"{str}\n"
    file.write(line)
    return
