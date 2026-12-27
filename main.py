from pathlib import Path

from ultralytics import YOLOWorld

MODEL_PATH = Path("models/yolov8s-world.pt")

if not MODEL_PATH.is_file():
    raise FileNotFoundError(MODEL_PATH)

# 学習済みモデルを読み込む
model = YOLOWorld(str(MODEL_PATH))

# 検出対象を指定
model.set_classes([
    "fried chicken",
    "deep fried chicken",
    "fried chicken pieces",
    "Japanese fried chicken",
    "karaage",
    "plate of fried chicken",
])

# チキンの検出
results = model.predict(
    source="samples/karaage1.jpg",
    conf=0.10,
    device="cpu",
)

result = results[0]

# 検出結果を保存
result.save(filename="outputs/result.jpg")

print(f"チキン検出数: {len(result.boxes)}")

for box in result.boxes:
    label = result.names[int(box.cls.item())]
    confidence = box.conf.item()
    coordinates = box.xyxy[0].tolist()

    print(f"検出対象: {label}")
    print(f"信頼度: {confidence:.2f}")
    print(f"座標: {coordinates}")
