from deep_translator import GoogleTranslator
from utils.file_contolller import dialogue, read_dialogue, save_data


def translate_dialogue(file, file_trasntale, lang, extension):
    """
    Translates dialogue lines from a subtitle file and saves the translated content to a new file.

    Args:
        file (str): Path to the input subtitle file.
        file_trasntale (str): Path to the output subtitle file where the translated content will be saved.
        lang (str): Target language code for translation (e.g., 'en' for English, 'es' for Spanish).

    Yields:
        str: Progress message indicating the number of processed lines out of the total lines.

    Notes:
        - This function uses the `GoogleTranslator` to perform the translation.
        - The translation process is performed line by line, and progress is yielded after each line.
        - The `dialogue`, `read_dialogue`, and `save_data` functions are assumed to handle file operations and data processing.
    """
    if extension == "ass":
        translator = GoogleTranslator(source='auto', target=lang)
        total_lines = dialogue(file, file_trasntale)
        processed = 0
        lines, is_finished = read_dialogue(file)
        while not is_finished:
            lines[-1] = lines[-1] if translator.translate(
                lines[-1]) == None else translator.translate(lines[-1])
            result = ",".join(lines)
            save_data(file_trasntale, result)
            processed += 1
            progress = f"{processed} of {total_lines}"
            yield progress
            lines, is_finished = read_dialogue(file)
