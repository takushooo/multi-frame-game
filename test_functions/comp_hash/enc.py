import ffmpeg
from PIL import Image
(
    ffmpeg
    .input('./main.png')
    .output('./test.mp4', vcodec='libx264', crf=23, preset='slow')
    .run()
)

im = Image.open('main.png')
im.save('out.jpg')