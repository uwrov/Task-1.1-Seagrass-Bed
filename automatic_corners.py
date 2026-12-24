# author: victor wong

import cv2
import numpy as np
from pathlib import Path

def find_largest_chunk(mat: cv2.typing.MatLike):
    _, binary = cv2.threshold(mat, 127, 255, cv2.THRESH_BINARY)
    num_labels, labels, stats, _ = cv2.connectedComponentsWithStats(binary, connectivity=8)

    if num_labels > 1:
        # find the component with the most white in it
        largest_label = 1 + np.argmax(stats[1:, cv2.CC_STAT_AREA])

        largest_component = np.zeros_like(binary)
        largest_component[labels == largest_label] = 255
    else:
        largest_component = np.zeros_like(binary)
    return largest_component

# def fast_corners(img):
#     '''
#     Use the fast corner detector to find (x,y) integer corner locations
#     :param img_resized:
#     :return: key point corner locations: list of int cv2.KeyPoints
#     '''
#     fast = cv2.FastFeatureDetector_create()
#     fast.setNonmaxSuppression(True)
#     fast.setThreshold(15)
#     kp_non_max = fast.detect(img, None) # List of cv2.KeyPoints
#     kp_non_max = (cv2.KeyPoint_convert(kp_non_max)).astype(int)  # float np.array of Nx2 (array of x,y points)
#     return kp_non_max #.astype(np.int)

def get_images():
    folder_path = Path("Image Samples")

    # gets all .jpg and .jpeg files (case-insensitive)
    return [
        str(file) for file in folder_path.iterdir() 
        if file.is_file() and file.suffix.lower() in {".jpg", ".jpeg"}
    ]

def get_corners(img: cv2.typing.MatLike):
    img = cv2.resize(img, (1000, 1000), interpolation=cv2.INTER_AREA)
    gray = cv2.cvtColor(img, cv2.IMREAD_GRAYSCALE)

    # remove light noise
    blurred = cv2.GaussianBlur(gray, (7, 7), 0)

    # detect edges
    edges = cv2.Canny(blurred, 20, 40)

    kernel = np.ones((5, 5), np.uint8)

    # main square + noise in the background
    dilated = cv2.dilate(edges, kernel, iterations=1)

    # keep only the main square
    large_comp = find_largest_chunk(dilated)

    fill = large_comp.copy()
    contours, _ = cv2.findContours(fill, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # fill to get a square
    cv2.drawContours(fill, contours, -1, 255, thickness=cv2.FILLED)
    contours, _ = cv2.findContours(fill, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # approximating a 4-sided polygon and extracting corners using approxPolyN
    square = np.zeros_like(fill)
    if len(contours) == 1:
        # flatten sides into straight lines; make less bumpy
        # use arcLength of contour for relativity to whole side for scale
        peri = cv2.arcLength(contours[-1], True)
        cleaned = cv2.approxPolyDP(contours[-1], 0.05 * peri, True)
        
        # estimate a 4 sided polygon
        corners = cv2.approxPolyN(cleaned, nsides=4)
        cv2.drawContours(square, [corners], -1, 255, 2)
        original_copy = img.copy()
        original_copy[square > 0] = (255, 0, 0)
        return corners
    else:
        return NotImplementedError
    

original_arr = get_images()
for img_src in original_arr:
    img = cv2.imread(img_src)
    get_corners(img)


# for img_src in original_arr:
#     img = cv2.imread(img_src)

#     # shrink because too large on screen for visual
#     img = cv2.resize(img, None, fx=0.3, fy=0.3)
#     gray = cv2.cvtColor(img, cv2.IMREAD_GRAYSCALE)

#     # remove light noise
#     blurred = cv2.GaussianBlur(gray, (7, 7), 0)

#     # detect edges
#     edges = cv2.Canny(blurred, 20, 40)

#     kernel = np.ones((5, 5), np.uint8)

#     # main square + noise in the background
#     dilated = cv2.dilate(edges, kernel, iterations=1)

#     # keep only the main square
#     large_comp = find_largest_chunk(dilated)

#     fill = large_comp.copy()
#     contours, _ = cv2.findContours(fill, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

#     # fill to get a square
#     cv2.drawContours(fill, contours, -1, 255, thickness=cv2.FILLED)
#     contours, _ = cv2.findContours(fill, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

#     # for visual purposes only, show the perimeter of the result of the dilation
#     outline = np.zeros_like(fill)
#     cv2.drawContours(outline, contours, -1, 255, thickness=2) # this time, find the perimeter


#     # approximating a 4-sided polygon and extracting corners using approxPolyN
#     square = np.zeros_like(fill)
#     for contour in contours:
#         # flatten sides into straight lines; make less bumpy
#         # use arcLength of contour for relativity to whole side for scale
#         peri = cv2.arcLength(contour, True)
#         cleaned = cv2.approxPolyDP(contour, 0.05 * peri, True)
        
#         # estimate a 4 sided polygon
#         corners = cv2.approxPolyN(cleaned, nsides=4)
#         cv2.drawContours(square, [corners], -1, 255, 2)
#         print(corners)
        
#     original_copy = img.copy()
#     original_copy[square > 0] = (255, 0, 0)

#     cv2.imshow("filled", fill)
#     cv2.imshow("largest_component", large_comp)
#     cv2.imshow("contours", outline)
#     cv2.imshow("square extraction", square)
#     cv2.imshow("original with square overlay", original_copy)
#     cv2.imwrite(f"Image Results/Perimeter/perimeter_{Path(img_src).name}", original_copy)
#     cv2.waitKey(0)
#     cv2.destroyAllWindows()
    