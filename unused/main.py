import os
import subprocess



# Input and output files
input_file = "videos/Basic Structure of an HTML Website _ Sigma Web Development Course - Tutorial #3.mp4"
output_file = "audios/sample.mp3"

# Run ffmpeg to extract 10 seconds of audio
subprocess.run([
    "ffmpeg",
    "-ss", "0",             # start at 0 sec
    "-i", input_file,       # input video
    "-t", "10",             # duration = 10 sec
    "-acodec", "libmp3lame",# encode as mp3 (safe option)
    output_file
])
