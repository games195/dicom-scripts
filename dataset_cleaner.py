import os
import cv2
import numpy as np
import shutil
import argparse

def parse_args():
    parser = argparse.ArgumentParser(description="Clean images based on Sobel and Canny edge detection.")
    parser.add_argument('input_folder', type=str, help='Path to the input folder containing images.')
    parser.add_argument('output_folder', type=str, help='Path to the output folder for removed images.')
    return parser.parse_args()

def clean_images(input_folder, output_folder):
    remove_count = 0

    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    for filename in os.listdir(input_folder):
        img_path = os.path.join(input_folder, filename)
        img = cv2.imread(img_path)

        if img is None:
            print(f"Could not read image {filename}. Skipping...")
            continue

        gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        def sobel_edge_detection(gray_img):
            # Calculate gradients in x and y directions
            sobelx = cv2.Sobel(gray_img, cv2.CV_64F, 1, 0, ksize=3)
            sobely = cv2.Sobel(gray_img, cv2.CV_64F, 0, 1, ksize=3)

            # Compute the magnitude of the gradient
            edges = np.sqrt(sobelx**2 + sobely**2)

            # Normalize to 0-255 range for consistent thresholding (optional, but good practice)
            edges_normalized = cv2.normalize(edges, None, 0, 255, cv2.NORM_MINMAX, cv2.CV_8U)

            # cv2.imshow('Sobel Edges', edges_normalized)

            # Thresholding to get binary edges
            mean_edges = np.mean(edges_normalized) # Using normalized edges for mean calculation

            return mean_edges

        def canny_edge_detection(gray_img, threshold1=100, threshold2=200):
            # Apply a Gaussian filter to reduce noise
            blurred = cv2.GaussianBlur(gray_img, (5, 5), 0)

            # Apply the Canny edge detector
            edges = cv2.Canny(blurred, threshold1, threshold2)

            # Normalize to 0-255 range for consistent thresholding (optional, but good practice)
            edges_normalized = cv2.normalize(edges, None, 0, 255, cv2.NORM_MINMAX, cv2.CV_8U)

            # cv2.imshow('Canny Edges', edges_normalized)

            # Calculate the mean value of the edges
            mean_edges = np.mean(edges_normalized)

            return mean_edges

        sobel = sobel_edge_detection(gray_img)
        canny = canny_edge_detection(gray_img) * 10

        if canny < 1:
            remove_count += 1
            shutil.move(img_path, os.path.join(output_folder, filename))
            # cv2.imshow('Image to Remove', img)
            print(f"Removing image {filename} with Canny mean: {canny}")

        # print(f'sobel: {sobel}')
        # print(f'canny: {canny}')
        # cv2.imshow('', img)
        # cv2.waitKey(0)
        # cv2.destroyAllWindows()

    print(f"Removed {remove_count} images from {input_folder}.")

if __name__ == "__main__":
    args = parse_args()
    input_folder = args.input_folder
    output_folder = args.output_folder

    if not os.path.exists(input_folder):
        print(f"Input folder {input_folder} does not exist.")
        exit(-1)

    clean_images(input_folder, output_folder)