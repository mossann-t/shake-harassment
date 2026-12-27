import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FONT_PATH = "/System/Library/Fonts/ヒラギノ角ゴシック W6.ttc"
FONT_SIZE = 32

font = ImageFont.truetype(FONT_PATH, FONT_SIZE)


def draw_caption(frame, box, text):
    image = Image.fromarray(
        cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    )

    draw = ImageDraw.Draw(image)

    x1, y1, x2, y2 = map(int, box)

    left, top, right, bottom = draw.textbbox(
        (0, 0),
        text,
        font=font,
        stroke_width=2,
    )

    text_width = right - left
    text_height = bottom - top

    frame_width, frame_height = image.size

    # シャケの画像の中央に合わせる
    x = (x1 + x2 - text_width) // 2

    # シャケの画像の下に配置する
    y = y2 + 10

    # 画面下部にはみ出す場合は上に表示する
    if y + text_height > frame_height:
        y = y1 - text_height - 10

    # 画面外にはみ出さないように調整する
    x = max(0, min(x, frame_width - text_width))
    y = max(0, min(y, frame_height - text_height))

    draw.text(
        (x - left, y - top),
        text,
        font=font,
        fill="white",
        stroke_width=2,
        stroke_fill="black",
    )

    frame[:] = cv2.cvtColor(
        np.array(image),
        cv2.COLOR_RGB2BGR,
    )