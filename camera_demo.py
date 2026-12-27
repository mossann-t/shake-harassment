import time
import random

import cv2
from ultralytics import YOLOWorld
from overlay import overlay_salmon
from caption import draw_caption

model = YOLOWorld("models/yolov8s-world.pt")

model.set_classes([
    "fried chicken",
    "deep fried chicken",
    "fried chicken pieces",
    "Japanese fried chicken",
    "karaage",
    "plate of fried chicken",
])

salmon = cv2.imread(
    "assets/salmon.png",
    cv2.IMREAD_UNCHANGED,
)

if salmon is None or salmon.ndim != 3 or salmon.shape[2] != 4:
    raise RuntimeError("透過PNGのシャケ画像を用意してください")

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    raise RuntimeError("カメラを起動できませんでした")

# セリフの候補
MESSAGES = [
    "クリスマスにはシャケを食え！",
    "ノーモアチキン！",
]

# シャケの表示保持時間（秒）
HOLD_SECONDS = 0.7

last_boxes = []
last_detected_at = 0.0
current_message = ""

try:
    while True:
        success, frame = camera.read()

        if not success:
            break

        results = model.predict(
            source=frame,
            conf=0.10,
            device="cpu",
            verbose=False,
        )

        annotated_frame = frame.copy()

        boxes = results[0].boxes.xyxy.cpu().tolist()
        now = time.monotonic()

        if boxes:
            # 新たにチキンを検出したときにセリフを選択
            if not last_boxes:
                current_message = random.choice(MESSAGES)

            last_boxes = boxes
            last_detected_at = now

        elif now - last_detected_at > HOLD_SECONDS:
            last_boxes = []
            current_message = ""

        # シャケを表示
        for box in last_boxes:
            overlay_salmon(annotated_frame, salmon, box)

        # セリフを表示
        for box in last_boxes:
            draw_caption(
                annotated_frame,
                box,
                current_message,
            )

        cv2.imshow("Chicken Detection", annotated_frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:
    camera.release()
    cv2.destroyAllWindows()