import ffmpeg
import sys
from tkinter import messagebox


def extract_sub_stream(path_video, path_output, stream_index=0):
    """
    Extracts a subtitle stream from a video file and saves it as a separate file.
    Args:
        path_video (str): The path to the input video file.
        path_output (str): The path to the output subtitle file (e.g.,  format).
        stream_index (int, optional): The index of the subtitle stream to extract. Defaults to 0.
    Raises:
        ffmpeg.Error: If an error occurs during the ffmpeg execution.
        Exception: For any other unexpected errors.
    Notes:
        - This function uses the `ffmpeg-python` library to interact with ffmpeg.
        - If no subtitle streams are found in the video, an error message is displayed.
        - The output file will be overwritten if it already exists.
    """

    try:
        # 1. Use ffprobe for get the info of streams
        info = ffmpeg.probe(path_video)
        # filter only subtitle stream
        subtitle_streams = [stream for stream in info['streams']
                            if stream['codec_type'] == 'subtitle']

        if not subtitle_streams:
            messagebox.showerror(
                "Error", "No subtitle streams were found in this video.")

        # 2. Build the ffmpeg command for extraction
        # -i path_video: input file
        # -map 0:s:i: selects the subtitle stream with index 'i'
        #    (e.g., 0:s:0 for the first subtitle stream)
        # path_output: output file
        input_stream = ffmpeg.input(path_video)

        output_stream = ffmpeg.output(
            input_stream[f's:{stream_index}'], path_output)

        # Map to the correct subtitle stream using the index
        # output_stream = ffmpeg.output(
        #     input_stream[f's:{stream_index}'], path_output)

        # 3. Execute the ffmpeg command
        # 'overwrite_output=True' allows overwriting the file if it already exists
        ffmpeg.run(output_stream, overwrite_output=True, quiet=True)

    except ffmpeg.Error as e:
        messagebox.showerror(
            "Error", f"An error occurred with ffmpeg: {sys.stderr}")
        # ffmpeg's error output for clear diagnostics
        messagebox.showerror(
            "Error", f"{e.stderr.decode()} No subtitle streams were found in this video. {sys.stderr}")

    except Exception as e:
        messagebox.showerror(
            "Error", f"An unexpected error occurred: {e}")
