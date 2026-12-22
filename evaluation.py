# author: victor wong

# for reference, it's 56/100

import cv2
import numpy as np
from pathlib import Path

def is_green(img: cv2.typing.MatLike) -> tuple[bool, int]:
    num_green = np.count_nonzero(img)
    # requires a simple majority green to pass
    return (np.count_nonzero(img) > (img.shape[0] * img.shape[1] / 2), num_green)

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
    results.append((Path(img_src).name, white_pixels/1000000))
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
            sub_mat = gray[y:y+kernel_size, x:x+kernel_size]
            green, num_green_pixels = is_green(sub_mat)
            if green:
                num_green += 1
    results.append((Path(img_src).name, num_green, num_green_pixels))
for result in results:
    print(result)


# submatrix sampling visualizer
for img_src in image_paths:
    img = cv2.imread(img_src)
    
    img_h, img_w = img.shape[:2]
    kernel_size = 20 # pixels
    step_size = 100
    start = (step_size - kernel_size) // 2
    
    for y in range(start, img_h + 1, step_size):
        for x in range(start, img_w + 1, step_size):
            cv2.rectangle(img, (y, x), (y+kernel_size, x+kernel_size), color=(255, 0, 0), thickness=1)
    while True:
        cv2.imshow("visualizer", img)
        cv2.imwrite(f"Image Results/Evaluation Visualizers/{Path(img_src).name}", img)
        if cv2.waitKey(20) & 0xFF == 27:
            break
