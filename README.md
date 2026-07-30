# Retinal Disease Detection System

A desktop-based retinal image classification system developed using **Python**, **TensorFlow**, **NumPy**, **Pillow**, and **Tkinter**.

The system allows users to upload a retinal fundus image, process the image using a trained deep-learning model, and display the predicted retinal disease class.

> **Disclaimer:** This project is developed for academic and educational purposes only. It is not intended to replace professional medical diagnosis. Prediction results should be reviewed by a qualified healthcare professional.

---

## Project Overview

Retinal diseases can affect vision and may cause permanent vision loss when they are not detected early.

This project applies deep learning and image processing techniques to analyse retinal fundus images. A trained TensorFlow model classifies the uploaded image into one of the retinal disease categories listed in the `labels.txt` file.

The application includes a simple graphical user interface that allows users to:

- Upload a retinal fundus image
- Preview the selected image
- Process the image
- Run the trained deep-learning model
- Display the predicted disease
- View the prediction confidence

---

## Objectives

The objectives of this project are:

- To develop a retinal disease detection system using deep learning
- To classify retinal fundus images based on trained disease categories
- To apply image preprocessing techniques before prediction
- To provide a simple and user-friendly desktop interface
- To demonstrate the use of artificial intelligence in medical image analysis
- To support preliminary retinal disease screening

---

## Main Features

- Retinal fundus image upload
- Image preview
- Automated image preprocessing
- TensorFlow-based disease classification
- Prediction confidence display
- External disease label file
- Desktop graphical user interface
- Trained model stored using TensorFlow SavedModel format
- Academic report included
- Simple and easy-to-use interface

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.9.13 | Main programming language |
| TensorFlow 2.11.1 | Deep-learning model loading and prediction |
| NumPy 1.23.5 | Numerical and image array processing |
| Pillow 9.3.0 | Image loading, resizing, and display |
| Tkinter | Desktop graphical user interface |
| TensorFlow SavedModel | Storage format for the trained model |

---

## Project Structure

```text
Retinal-Disease-Detection/
│
├── dataset/
│   └── Retinal image dataset
│
├── model/
│   └── saved_model/
│       └── Trained TensorFlow model files
│
├── report/
│   └── Supporting project documentation
│
├── 1.png
│   └── Sample image or project screenshot
│
├── labels.txt
│   └── Retinal disease class labels
│
├── main_gui.py
│   └── Main Python graphical user interface
│
├── retina_report.pdf
│   └── Complete project report
│
└── README.md
    └── Project documentation
