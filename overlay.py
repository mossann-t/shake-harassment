import cv2


def overlay_salmon(frame, salmon, box):
    # 検出座標を整数に変換
    x1, y1, x2, y2 = map(int, box)

    # 画面外にはみ出さないように調整
    height, width = frame.shape[:2]

    x1 = max(0, x1)
    y1 = max(0, y1)
    x2 = min(width, x2)
    y2 = min(height, y2)

    if x2 <= x1 or y2 <= y1:
        return frame

    # シャケ画像を検出領域の大きさに変更
    resized = cv2.resize(
        salmon,
        (x2 - x1, y2 - y1),
    )

    # RGB相当の色データと透明度を分離
    salmon_bgr = resized[:, :, :3]
    alpha = resized[:, :, 3:4].astype("float32") / 255.0

    # カメラ映像にシャケを合成
    roi = frame[y1:y2, x1:x2]

    frame[y1:y2, x1:x2] = (
        salmon_bgr * alpha
        + roi * (1.0 - alpha)
    ).astype("uint8")

    return frame
