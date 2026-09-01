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

## Application Screenshots

### Main Page Before Analysis

The main interface allows the user to select and upload a retinal fundus image before running the disease classification model.

<p align="center">
  <img src="screenshots/Main%20page%20before%20analysis.png" alt="Main Page Before Analysis" width="800">
</p>

### Main Page After Analysis

After processing the retinal fundus image, the system displays the predicted retinal disease together with the model's prediction results.

<p align="center">
  <img src="screenshots/Main%20page%20after%20analysis.png" alt="Main Page After Analysis" width="800">
</p>

### Retinal Disease Dataset

The dataset contains retinal fundus images belonging to four retinal disease categories and is used for training the image classification model.

<p align="center">
  <img src="screenshots/Dataset%20of%20all%204%20retinal%20disease%20retrieved%20from%20Kaggle.png" alt="Retinal Disease Dataset" width="800">
</p>

### Model Training Using Teachable Machine

Google Teachable Machine was used to organise the retinal image classes and train the image classification model.

<p align="center">
  <img src="screenshots/Using%20Teachable%20Machine%20to%20train%20the%20model.png" alt="Training Model Using Teachable Machine" width="800">
</p>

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
| Google Teachable Machine | Model training |
| Kaggle | Retinal image dataset source |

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
├── screenshots/
│   ├── Dataset of all 4 retinal disease retrieved from Kaggle.png
│   ├── Main page after analysis.png
│   ├── Main page before analysis.png
│   └── Using Teachable Machine to train the model.png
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
```

---

## How the System Works

1. The user launches the desktop application.
2. The user uploads a retinal fundus image.
3. The selected retinal image is displayed in the application.
4. The image is preprocessed to match the model's required input format.
5. The trained TensorFlow model analyses the retinal image.
6. The model generates prediction scores for the available disease classes.
7. The class with the highest prediction score is selected.
8. The predicted retinal disease and confidence score are displayed to the user.

---

## Model Development

The retinal disease classification model was developed using a supervised image classification workflow.

### Dataset

The retinal fundus image dataset was obtained from **Kaggle** and contains images representing four retinal disease categories.

The images were organised according to their respective classes before being used for model training.

<p align="center">
  <img src="screenshots/Dataset%20of%20all%204%20retinal%20disease%20retrieved%20from%20Kaggle.png" alt="Retinal Disease Dataset" width="800">
</p>

### Model Training

**Google Teachable Machine** was used to train the image classification model.

The training process involved:

1. Collecting retinal fundus images from the dataset.
2. Organising the images into their respective disease classes.
3. Uploading the classified images into Google Teachable Machine.
4. Training the image classification model.
5. Exporting the trained model.
6. Integrating the exported model into the Python desktop application.
7. Using TensorFlow to perform predictions on newly uploaded retinal images.

<p align="center">
  <img src="screenshots/Using%20Teachable%20Machine%20to%20train%20the%20model.png" alt="Google Teachable Machine Model Training" width="800">
</p>

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/Retinal-Disease-Detection.git
cd Retinal-Disease-Detection
```

### 2. Install Required Dependencies

```bash
pip install tensorflow==2.11.1 numpy==1.23.5 Pillow==9.3.0
```

> **Note:** Tkinter is included with most standard Python installations. Depending on the operating system, it may need to be installed separately.

### 3. Run the Application

```bash
python main_gui.py
```

---

## Requirements

The project was developed using:

```text
Python 3.9.13
TensorFlow 2.11.1
NumPy 1.23.5
Pillow 9.3.0
Tkinter
```

Using compatible versions is recommended to avoid TensorFlow dependency or model-loading issues.

---

## Model

The trained deep-learning model is stored using the **TensorFlow SavedModel** format:

```text
model/
└── saved_model/
```

The application loads the trained model and uses it to classify retinal fundus images.

The retinal disease class names are stored separately in:

```text
labels.txt
```

The final prediction is determined based on the class with the highest model prediction score.

---

## Use Cases

This project can be used for:

- Academic demonstrations of deep learning
- Medical image classification research
- Computer vision experimentation
- Retinal image analysis
- AI-based healthcare project demonstrations
- Learning TensorFlow model deployment with Python GUI applications

---

## Limitations

- Prediction accuracy depends on the quality and diversity of the training dataset.
- Images significantly different from the training data may produce unreliable predictions.
- The model may not generalise equally well to images captured using different retinal cameras or imaging conditions.
- Prediction confidence should not be interpreted as clinical certainty.
- The system has not been clinically validated.
- The application is intended for academic purposes rather than real-world medical diagnosis.

---

## Disclaimer

This retinal disease detection system is an **academic and educational project**.

It is **not a medical device** and should not be used as a substitute for diagnosis, treatment, or professional medical advice.

Any prediction produced by this system should be interpreted only as a demonstration of machine-learning-based image classification.

---

## Author

**Shomeswaran**

Bachelor of Computer Science (Software Development) with Honours  
Universiti Teknikal Malaysia Melaka (UTeM)

---

## License

This project is intended primarily for **academic and educational purposes**.
