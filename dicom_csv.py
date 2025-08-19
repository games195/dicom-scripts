import argparse
import glob
import os

import pandas as pd
import pydicom

def parse_args():
    parser = argparse.ArgumentParser(description="Create a CSV file from DICOM files.")
    parser.add_argument("input_directory", help="Directory containing DICOM files")
    return parser.parse_args()

def create_csv_from_dicom(input_directory, output_csv):
    # Create an empty DataFrame
    df = pd.DataFrame()

    # Iterate through all DICOM files in the specified directory
    for dicom_file in glob.glob(os.path.join(input_directory, '*.dcm')):
        ds = pydicom.dcmread(dicom_file)

        # Extract relevant information from the DICOM dataset
        df = pd.concat([df, pd.DataFrame.from_records([{
            'Name': ds.PatientName,
            'ID': ds.PatientID,
            'Data': ds.AcquisitionDate,
            'SeriesDescription': ds.SeriesDescription,
            'StudyDescription': ds.StudyDescription,
            'PatientComments': ds.PatientComments,
            'ImageComments': ds.ImageComments,
            'Filename': os.path.basename(dicom_file)
        }])])

    # Save the DataFrame to a CSV file
    df.to_csv(output_csv, index=False)
    print(f"CSV file created: {output_csv}")

if __name__ == "__main__":
    args = parse_args()
    input_directory = args.input_directory
    output_csv = f'{os.path.basename(input_directory)}.csv'

    # Check if the directory exists
    if not os.path.isdir(input_directory):
        print(f"Error: The directory {input_directory} does not exist.")
        exit(-1)

    # Create CSV from DICOM files
    create_csv_from_dicom(input_directory, output_csv)