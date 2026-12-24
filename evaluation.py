# author: victor wong

# for reference, it's 56/100

import cv2
import numpy as np
from pathlib import Path

def is_green(img: cv2.typing.MatLike) -> tuple[bool, int]:
    num_green = np.count_nonzero(img)
    # requires a simple majority green to pass
    return (np.count_nonzero(img) > (img.shape[0] * img.shape[1] / 2), num_green)

def evaluate(img: cv2.typing.MatLike, img_path: Path):
    print("Pixel Percentage Evaluation")
    result = ""
    white_pixels = cv2.countNonZero(img)
    result = (Path(img_path).name, white_pixels/1000000)
    print(result)
        
    print("Submatrix Sampling Evaluation")
    result = ""
    num_green = 0
    
    img_h, img_w = img.shape[:2]
    
    kernel_size = 20 # pixels
    step_size = 100
    start = (step_size - kernel_size) // 2
    
    for y in range(start, img_h + 1, step_size):
        for x in range(start, img_w + 1, step_size):
            sub_mat = img[y:y+kernel_size, x:x+kernel_size]
            green, num_green_pixels = is_green(sub_mat)
            if green:
                num_green += 1
    result = (Path(img_path).name, num_green, num_green_pixels)
    print(result)

# # submatrix sampling visualizer
# for img_src in image_paths:
#     img = cv2.imread(img_src)
    
#     img_h, img_w = img.shape[:2]
#     kernel_size = 20 # pixels
#     step_size = 100
#     start = (step_size - kernel_size) // 2
    
#     for y in range(start, img_h + 1, step_size):
#         for x in range(start, img_w + 1, step_size):
#             cv2.rectangle(img, (y, x), (y+kernel_size, x+kernel_size), color=(255, 0, 0), thickness=1)
#     while True:
#         cv2.imshow("visualizer", img)
#         cv2.imwrite(f"Image Results/Evaluation Visualizers/{Path(img_src).name}", img)
#         if cv2.waitKey(20) & 0xFF == 27:
#             break
