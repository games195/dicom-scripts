import argparse
import os

import pydicom

def parse_args():
    parser = argparse.ArgumentParser(description="Print DICOM informations.")
    parser.add_argument("input_file", help="Path of a DICOM file")
    return parser.parse_args()

def extract_dicom_info(dicom_file):
    # Read the DICOM file
    ds = pydicom.dcmread(dicom_file)

    # Print relevant DICOM information
    print(f"Patient Name: {ds.PatientName}")
    print(f"Patient ID: {ds.PatientID}")
    print(f"Acquisition Date: {ds.AcquisitionDate}")
    print(f"Series Description: {ds.SeriesDescription}")
    print(f"Study Description: {ds.StudyDescription}")
    print(f"Patient Comments: {ds.PatientComments}")
    print(f"Image Comments: {ds.ImageComments}")

if __name__ == "__main__":
    args = parse_args()
    dicom_file = args.input_file

    # Check if the file exists
    if not os.path.isfile(dicom_file):
        print(f"Error: The file {dicom_file} does not exist.")
        exit(-1)

    # Extract DICOM information
    extract_dicom_info(dicom_file)