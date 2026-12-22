# author: victor wong

# for reference, it's 56/100

import cv2
import numpy as np
from pathlib import Path

def is_green(img: cv2.typing.MatLike) -> bool:
    return np.count_nonzero(img) > (img.shape[0] * img.shape[1] / 2)

folder = Path("Image Results").resolve()
valid_exts = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
image_paths = [str(p) for p in folder.rglob("*") if p.suffix.lower() in valid_exts]

results = []

# evaluate using pixels percentages
print("Pixel Percentage Evaluation")
results = []
for img_src in image_paths:
    img = cv2.imread(img_src)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    white_pixels = cv2.countNonZero(gray)
    results.append((img_src, white_pixels/1000000))
for result in results:
    print(result)

# evaluate using middle matrix in each pixel
print("Submatrix Sampling Evaluation")
results = []
for img_src in image_paths:
    img = cv2.imread(img_src)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    num_green = 0
    
    img_h, img_w = img.shape[:2]
    
    kernel_size = 20 # pixels
    step_size = 100
    start = (step_size - kernel_size) // 2
    
    for y in range(start, img_h + 1, step_size):
        for x in range(start, img_w + 1, step_size):
            sub_mat = img[y:y+kernel_size, x:x+kernel_size]
            if is_green(sub_mat):
                num_green += 1
    results.append((img_src, num_green))
for result in results:
    print(result)
