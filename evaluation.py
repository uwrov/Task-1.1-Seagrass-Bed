# author: victor wong

# for reference, it's 56/100

import cv2
import numpy as np
from pathlib import Path

folder = Path("Image Results").resolve()
valid_exts = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
image_paths = [str(p) for p in folder.rglob("*") if p.suffix.lower() in valid_exts]

results = []

# evaluate using pixels percentages
print("Pixel Percentage Evaluation")
for img_src in image_paths:
    img = cv2.imread(img_src)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    white_pixels = cv2.countNonZero(gray)
    results.append((img, white_pixels/1000000))
for result in results:
    print(result)
