# author: victor wong

import cv2
import numpy as np
from pathlib import Path

def mouse_callback(event, x, y, flags, param):
    # unpack data from param
    points = param["points"]
    img = param["img"]

    if event == cv2.EVENT_LBUTTONDOWN and len(points) < 4:
        points.append([x, y])
        
        # draw visual marker
        cv2.circle(img, (x, y), 6, (0, 0, 255), -1)
        cv2.imshow("labelling", img)
        
state = {
    "points": [],
    "img": img_src.copy()
}

cv2.namedWindow("labelling")
cv2.setMouseCallback("labelling", mouse_callback, param=state)
while len(state["points"]) < 4:
    cv2.imshow("labelling", state["img"])
    if cv2.waitKey(20) & 0xFF == 27:
        break
cv2.destroyWindow("labelling")

# src points; extract manually or automatically?
# initially manual, but will consider auto
# clockwise corners
pts_src = np.array(state["points"], dtype=np.float32)

width, height = 1000, 1000
pts_dst = np.array(
    [[0, 0], [width - 1, 0], [width - 1, height - 1], [0, height - 1]],
    dtype=np.float32,
)

H, status = cv2.findHomography(pts_src, pts_dst)
img_warped = cv2.warpPerspective(img_src, H, (width, height))

cv2.imshow("Warped Image", img_warped)
cv2.imwrite("Image Results/warped_image", img_warped)
cv2.waitKey(0)
def get_images():
    folder_path = Path("Image Samples")

    # gets all .jpg and .jpeg files (case-insensitive)
    return [
        file.name for file in folder_path.iterdir() 
        if file.is_file() and file.suffix.lower() in {".jpg", ".jpeg"}
    ]

img_arr = get_images()

for img in img_arr:

    img_src = cv2.imread(f"Image Samples/{img}")
    # adjust to 1000x1000 pixels, ~100x100 pixels per square (good enough for making informed choices?)
    img_src = cv2.resize(img_src, (1000, 1000), interpolation=cv2.INTER_AREA)
            
    state = {
        "points": [],
        "img": img_src.copy()
    }

    cv2.namedWindow("labelling")
    cv2.setMouseCallback("labelling", mouse_callback, param=state)
    while len(state["points"]) < 4:
        cv2.imshow("labelling", state["img"])
        if cv2.waitKey(20) & 0xFF == 27:
            break
    cv2.destroyWindow("labelling")

    # src points; extract manually or automatically?
    # initially manual, but will consider auto
    # clockwise corners
    pts_src = np.array(state["points"], dtype=np.float32)

    width, height = 1000, 1000
    pts_dst = np.array(
        [[0, 0], [width - 1, 0], [width - 1, height - 1], [0, height - 1]],
        dtype=np.float32,
    )

    H, status = cv2.findHomography(pts_src, pts_dst)
    img_warped = cv2.warpPerspective(img_src, H, (width, height))

    cv2.imshow("Warped Image", img_warped)
    cv2.imwrite(f"Image Results/warped_image_{img}", img_warped)
    cv2.waitKey(0)

