import cv2
import numpy as np
import os

# Set up criteria for termination of corner sub-pixel accuracy search
criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001)

# Prepare object points for a checkerboard
checkerboard_size = (7, 6)  # Number of internal corners per a chessboard row and column
objp = np.zeros((checkerboard_size[0] * checkerboard_size[1], 3), np.float32)
objp[:, :2] = np.mgrid[0:checkerboard_size[0], 0:checkerboard_size[1]].T.reshape(-1, 2)

# Lists to store object points and image points from all images
objpoints = []  # 3d points in real-world space
imgpoints = []  # 2d points in image plane

# Define the paths to your checkerboard images
images = [f'checkerboard{i}.jpg' for i in range(10)]  # Replace with actual paths to checkerboard images

for fname in images:
    # Load the image
    img = cv2.imread(fname)
    if img is None:
        print(f"Error: Failed to load image {fname}. Skipping this file.")
        continue  # Skip to the next image if loading failed

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Find the chessboard corners
    ret, corners = cv2.findChessboardCorners(gray, checkerboard_size, None)

    # If found, add object points and refine image points
    if ret:
        objpoints.append(objp)

        # Refine corner detection for sub-pixel accuracy
        corners2 = cv2.cornerSubPix(gray, corners, (11, 11), (-1, -1), criteria)
        imgpoints.append(corners2)

        # Draw and display the corners
        cv2.drawChessboardCorners(img, checkerboard_size, corners2, ret)
        cv2.imshow('Checkerboard Corners', img)
        cv2.waitKey(500)
    else:
        print(f"Checkerboard corners not found in image {fname}")

# Destroy any open windows
cv2.destroyAllWindows()

# Perform camera calibration to obtain camera matrix, distortion coefficients, etc.
if objpoints and imgpoints:
    ret, camera_matrix, dist_coeffs, rvecs, tvecs = cv2.calibrateCamera(objpoints, imgpoints, gray.shape[::-1], None, None)

    # Save the calibration results
    np.save("camera_matrix.npy", camera_matrix)
    np.save("dist_coeffs.npy", dist_coeffs)

    print("Camera matrix:\n", camera_matrix)
    print("Distortion coefficients:\n", dist_coeffs)
else:
    print("Calibration was not successful. Make sure all images contain the checkerboard.")
