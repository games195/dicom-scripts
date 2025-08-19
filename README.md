# DICOM Scripts

A collection of Python utilities for working with DICOM medical imaging files. These scripts provide functionality for viewing, extracting information, exporting images, and cleaning datasets from DICOM files.

## Features

### 📋 DICOM Information Extraction
- **`dicom_info.py`** - Extract and display metadata from DICOM files
- **`dicom_csv.py`** - Generate CSV reports from DICOM file collections

### 🖼️ Image Processing
- **`dicom_viewer.py`** - Interactive DICOM image viewer with navigation
- **`dicom_image_exporter.py`** - Export DICOM images to standard formats (JPEG)
- **`dataset_cleaner.py`** - Clean image datasets using edge detection algorithms

## Requirements

```bash
pip install pydicom pandas pillow opencv-python matplotlib numpy
```