# author: victor wong

import cv2
import numpy as np
from pathlib import Path

# supposed "good" hsv bounds; src: google
# will change from testing
lower_green = np.array([35, 50, 50]) # first try!
upper_green = np.array([85, 255, 255]) # first try!

# lower_white = np.array([0, 0, 200])
# upper_white = np.array([179, 40, 255])

lower_white = np.array([0, 0, 150])    # Lowered V from 200 to 150
upper_white = np.array([179, 65, 255]) # Raised S from 40 to 65

def get_images():
    folder_path = Path("Image Results")

    # gets all .jpg and .jpeg files (case-insensitive)
    return [
        str(file) for file in folder_path.iterdir() 
        if file.is_file() and file.suffix.lower() in {".jpg", ".jpeg"}
    ]
    
def filter_color(img: cv2.typing.MatLike, method=""):
    img = cv2.resize(img, (1000, 1000), interpolation=cv2.INTER_AREA)
    if method == "ExG":
        b, g, r = cv2.split(img.astype(np.float32))
        exg = 2*g - r - b
        green_mask = (exg > 30).astype(np.uint8) * 255
        return green_mask
    else:
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        green_mask = cv2.inRange(hsv, lower_green, upper_green)
        return green_mask
        

# warped_img_src_arr = get_images()

# for img_src in warped_img_src_arr:
#     img = cv2.imread(img_src)
    
#     # adjust to 1000x1000 pixels, ~100x100 pixels per square
#     img = cv2.resize(img, (1000, 1000), interpolation=cv2.INTER_AREA)
#     hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
#     white_mask = cv2.inRange(hsv, lower_white, upper_white)
#     # white_mask = cv2.bitwise_not(white_mask) # flip mask from black to white
#     green_mask = cv2.inRange(hsv, lower_green, upper_green)
#     overlap_mask = cv2.bitwise_and(white_mask, green_mask)
    
#     while True:
#         cv2.imshow("white mask", white_mask)
#         cv2.imshow("green_mask", green_mask)
#         cv2.imshow("overlap", overlap_mask)
#         cv2.imwrite(f"Image Results/Green and White Overlap Mask/gw_mask_{Path(img_src).name}", overlap_mask)
#         cv2.imwrite(f"Image Results/White Masks/white_mask_{Path(img_src).name}", white_mask)
#         cv2.imwrite(f"Image Results/Green Masks/HSV/green_mask_{Path(img_src).name}", green_mask)
#         if cv2.waitKey(20) & 0xFF == 27:
#             break
        
# # exploring a second avenue of color filtering using RGB and "excess green" concept
# for img_src in warped_img_src_arr:
#     img = cv2.imread(img_src)
    
#     # adjust to 1000x1000 pixels, ~100x100 pixels per square
#     img = cv2.resize(img, (1000, 1000), interpolation=cv2.INTER_AREA)
#     b, g, r = cv2.split(img.astype(np.float32))
#     exg = 2*g - r - b
#     green_mask = (exg > 30).astype(np.uint8) * 255
#     while True:
#         cv2.imshow("green_mask", green_mask)
#         cv2.imwrite(f"Image Results/Green Masks/ExG/green_mask_{Path(img_src).name}", green_mask)
#         if cv2.waitKey(20) & 0xFF == 27:
#             break
    
# process: initialize with basic green filtering
# mean of all of that green
# graph green dist
# basic white filtering
# mean of all of that white
# graph white dist

# graph green distribution, solve for gaussian
# we will use excess green formula to eval
# EG = 2G-R-B



# graph white distribution, solve for gaussian

# graph noise + gray divider lines?