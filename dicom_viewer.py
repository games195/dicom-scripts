import argparse
import os

import matplotlib.pyplot as plt
import pydicom
from matplotlib.widgets import Slider

def parse_args():
    parser = argparse.ArgumentParser(description="View DICOM images.")
    parser.add_argument("dicom_file", type=str, help="Path to the DICOM file.")
    return parser.parse_args()

def view_dicom_images(dicom_file):
    ds = pydicom.dcmread(dicom_file)

    # Get the number of images
    images = ds.pixel_array
    num_images = images.shape[0] if len(images.shape) > 2 else 1

    # Initial index
    current_index = 0

    def update_figure(index):
        ax.clear()
        ax.imshow(images[index], cmap="gray")
        ax.set_title(f"File: {os.path.basename(dicom_file)}\nIndex: {index}")
        fig.canvas.draw()

    # Create the window
    fig, ax = plt.subplots()
    plt.subplots_adjust(bottom=0.25)

    # Slider for navigation
    ax_slider = plt.axes([0.2, 0.1, 0.6, 0.03])
    slider = Slider(ax_slider, 'Index', 0, num_images - 1, valinit=0, valstep=1)

    def slider_update(val):
        current_index = int(slider.val)
        update_figure(current_index)

    slider.on_changed(slider_update)
    update_figure(current_index)
    plt.show()

if __name__ == "__main__":
    args = parse_args()
    dicom_file = args.dicom_file

    if not os.path.exists(dicom_file):
        print(f"File {dicom_file} does not exist.")
        exit(-1)

    view_dicom_images(dicom_file)