import cv2
import numpy as np
from pathlib import Path
from automatic_corners import get_corners
from homography import homography_warp
from color_filtering import filter_color
from evaluation import evaluate

lower_green = np.array([35, 50, 50])
upper_green = np.array([85, 255, 255])

lower_white = np.array([0, 0, 150])
upper_white = np.array([179, 65, 255])

def get_images(path: str):
    folder_path = Path(path)

    # gets all .jpg and .jpeg files (case-insensitive)
    return [
        file for file in folder_path.iterdir() 
        if file.is_file() and file.suffix.lower() in {".jpg", ".jpeg"}
    ]
    
def homography_warp(img: cv2.typing.MatLike, corners):
    img = cv2.imread('Image Samples/2.jpg')
    # adjust to 1000x1000 pixels, ~100x100 pixels per square (good enough for making informed choices?)
    img = cv2.resize(img, (1000, 1000), interpolation=cv2.INTER_AREA)

    width, height = 1000, 1000
    pts_dst = np.array(
        [[0, 0], [width - 1, 0], [width - 1, height - 1], [0, height - 1]],
        dtype=np.float32,
    )

    H, status = cv2.findHomography(corners, pts_dst)
    img_warped = cv2.warpPerspective(img, H, (width, height))

    return img_warped

def filter_color(img: cv2.typing.MatLike, method=""):
    img = cv2.resize(img, (1000, 1000), interpolation=cv2.INTER_AREA)
    if method == "ExG":
        b, g, r = cv2.split(img.astype(np.float32))
        exg = 2*g - r - b
        green_mask = (exg > 30).astype(np.uint8) * 255
        return green_mask
    else:
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        # white_mask = cv2.inRange(hsv, lower_white, upper_white)
        # white_mask = cv2.bitwise_not(white_mask) # flip mask from black to white
        green_mask = cv2.inRange(hsv, lower_green, upper_green)
        # overlap_mask = cv2.bitwise_and(white_mask, green_mask)    
        green_mask = cv2.inRange(hsv, lower_green, upper_green)
        return green_mask
    
def is_green(img: cv2.typing.MatLike) -> tuple[bool, int]:
    '''
    helper function for evaluate, determines if a majority of pixels in the given image matrix are white (pass in a green mask)
    '''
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
    
image_arr = get_images("Image Samples")

for img_src in image_arr:
    img = cv2.imread(str(img_src))
    corners = get_corners(img)
    warped = homography_warp(img, corners)
    green_mask = filter_color(warped)
    evaluate(green_mask, img_src)