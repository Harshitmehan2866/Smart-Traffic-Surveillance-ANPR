
# Smart Traffic Surveillance & Automatic Number Plate Recognition (ANPR)

## Project Overview
An AI-powered traffic surveillance prototype that combines YOLO-based vehicle
and number plate detection, EasyOCR text recognition, vehicle association,
multi-frame OCR voting, and restricted-zone monitoring.

## Key Features
- Indian vehicle number plate detection using custom-trained YOLO11n.
- Number plate text extraction using EasyOCR.
- Adaptive image preprocessing for OCR.
- Multi-frame OCR voting and confidence-weighted voting.
- Vehicle detection using pretrained YOLO11n.
- Association of detected plates with vehicles.
- ByteTrack-based plate tracking experiments.
- Restricted-zone entry monitoring.
- Timestamped violation evidence generation.
- CSV traffic record generation.
- Streamlit dashboard for traffic monitoring.

## Technology Stack
- Python
- PyTorch
- Ultralytics YOLO11n
- OpenCV
- EasyOCR
- ByteTrack
- Pandas
- Matplotlib
- Streamlit

## Dataset
IURS Indian Number Plate Dataset.

Source: https://data.mendeley.com/datasets/sxrnr7hwtk/1

The dataset was converted from COCO annotations into YOLO format.

## Number Plate Detection Results

Independent test split:
- Images: 802
- Instances: 852
- Precision: 98.57%
- Recall: 97.40%
- mAP@50: 98.64%
- mAP@50-95: 75.85%

These metrics evaluate number plate detection, not OCR text accuracy.

## Project Structure

- models/: Trained YOLO weights.
- dashboard/: Streamlit application.
- evidence/: Demonstration evidence images.
- reports/: Traffic records in CSV format.
- dataset_config/: YOLO dataset configuration.
- documentation/: Project documentation.

## Running the Dashboard

Install dependencies:

pip install streamlit pandas matplotlib

Run:

streamlit run dashboard/app.py

Note: Update the CSV_PATH and IMAGE_PATH variables in app.py
to match your local project folder.

## Limitations
- OCR results have not been evaluated against text-transcription ground truth.
- Restricted-zone coordinates are manually defined for demonstration.
- Zone-entry detection is not a legally validated traffic violation system.
- Vehicle tracking and multi-frame voting require further testing on
  continuous real-world traffic footage.

## Author
Harshit Mehan
B.Tech - Data Science
MRIIRS, Faridabad

Academic Project
