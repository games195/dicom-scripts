import argparse
import os
import glob

import numpy as np
import pydicom
from PIL import Image

def parse_args():
    parser = argparse.ArgumentParser(description="Export DICOM images from folder.")
    parser.add_argument("dicom_folder", type=str, help="Path to the folder containing DICOM files.")
    parser.add_argument("output_folder", type=str, help="Path to the output folder for images.")
    return parser.parse_args()

def export_dicom_images(dicom_folder, output_folder):
    # Ensure the output folder exists
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    for dicom_file in glob.glob(os.path.join(dicom_folder, '*.dcm')):
        dicom_file_path = os.path.join(dicom_folder, dicom_file)

        try:
            ds = pydicom.dcmread(dicom_file_path)
            pixel_array = ds.pixel_array
        except Exception as e:
            print(f"Error reading from {dicom_file}: {e}")
            continue

        # Iterate through each image in the DICOM file
        for index, image in enumerate(pixel_array):
            image_name = f"{dicom_file}__{index}.jpg"

            # Extract window/level values from DICOM metadata
            try:
                window_center = ds.WindowCenter
                window_width = ds.WindowWidth

                # Handle multiple values (sometimes stored as arrays)
                if hasattr(window_center, '__len__') and len(window_center) > 1:
                    window_center = window_center[0]
                if hasattr(window_width, '__len__') and len(window_width) > 1:
                    window_width = window_width[0]

                # Apply windowing
                img_min = window_center - window_width // 2
                img_max = window_center + window_width // 2
                windowed_image = np.clip(image.astype(float), img_min, img_max)
                scaled_image = ((windowed_image - img_min) / (img_max - img_min)) * 255.0
                scaled_image = np.uint8(scaled_image)

            except AttributeError:
                # Fallback to your original method if window/level not available
                print(f"No window/level found for {dicom_file}, using min-max scaling")
                new_image = image.astype(float)
                if new_image.max() > 0:
                    scaled_image = (np.maximum(new_image, 0) / new_image.max()) * 255.0
                else:
                    scaled_image = np.zeros_like(new_image)
                scaled_image = np.uint8(scaled_image)

            final_image = Image.fromarray(scaled_image)
            final_image.save(os.path.join(output_folder, image_name), format='JPEG')

if __name__ == "__main__":
    args = parse_args()
    dicom_folder = args.dicom_folder
    output_folder = args.output_folder

    if not os.path.exists(dicom_folder):
        print(f"Folder {dicom_folder} does not exist.")
        exit(-1)

    export_dicom_images(dicom_folder, output_folder)