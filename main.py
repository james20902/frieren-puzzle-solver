import cv2 as cv
import matplotlib.pyplot as plt
import numpy as np

puzzle = cv.imread("JIGS-008961.jpg", cv.IMREAD_GRAYSCALE)
# img2 = cv.imread("box_in_scene.png", cv.IMREAD_GRAYSCALE)  # trainImage
piece_size = 3.85  # cm squared
board_length = 75  # cm
board_height = 50  # cm

# get pixel to irl measurement conversion factors
pixel_to_cm = board_length / puzzle.shape[1]
cm_to_pixel = 1 / pixel_to_cm

coordinates_cm = [
    ((piece_size / 2) + x * piece_size, (piece_size / 2) + y * piece_size)
    for x in range(int(board_length / piece_size))
    for y in range(int(board_height / piece_size))
]

for coord in coordinates_cm:
    print(coord)
    x_start = int((coord[0] - piece_size / 2) * cm_to_pixel)
    y_start = int((coord[1] - piece_size / 2) * cm_to_pixel)
    x_end = x_start + int(piece_size * cm_to_pixel)
    y_end = y_start + int(piece_size * cm_to_pixel)

    cv.imshow(
        "test1", puzzle[y_start:y_end, x_start:x_end]
    )  # images look good, but running into the end? res might be low or conversion bad
    cv.waitKey(0)

cv.destroyAllWindows()


# # Initiate SIFT detector
# sift = cv.SIFT_create()

# # find the keypoints and descriptors with SIFT
# kp1, des1 = sift.detectAndCompute(img1, None)
# kp2, des2 = sift.detectAndCompute(img2, None)

# # FLANN parameters
# FLANN_INDEX_KDTREE = 1
# index_params = dict(algorithm=FLANN_INDEX_KDTREE, trees=5)
# search_params = dict(checks=50)  # or pass empty dictionary

# flann = cv.FlannBasedMatcher(index_params, search_params)

# matches = flann.knnMatch(des1, des2, k=2)

# # Need to draw only good matches, so create a mask
# matchesMask = [[0, 0] for i in range(len(matches))]

# # ratio test as per Lowe's paper
# for i, (m, n) in enumerate(matches):
#     if m.distance < 0.7 * n.distance:
#         matchesMask[i] = [1, 0]
