# Real vs Fake Image Classifier

A deep learning based web application that classifies whether an uploaded image is **Real** or **AI/Fake Generated**.  
The model is built using **TensorFlow/Keras** and deployed as a web API using **FastAPI**.

---

# Project Overview

With the increasing use of AI image generators, it is becoming difficult to distinguish between real and AI-generated images. This project uses a **Convolutional Neural Network (CNN)** to automatically classify images as:

- Real Image
- Fake / AI Generated Image

The model is served using a **REST API** and a simple web interface where users can upload an image and get predictions instantly.

---
---

# Live Demo

You can try the deployed application here:

🔗 **Project Link:**  
https://real-fake-img-classifier.onrender.com

Upload an image and the model will predict whether it is **Real** or **Fake (AI Generated)**.

---

# Important Note

⚠️ **Model Limitation**

This model has been trained specifically on images that contain **human faces**.  
Therefore, it performs well when the uploaded image includes a **human face similar to the training data**.

Images that do **not contain human faces** (for example: landscapes, animals, objects, etc.) may **not be classified correctly**, because the model has not been trained on those types of images.

For best results, please upload **human face images only**.

---

# Features

- Image upload through web interface
- Real vs Fake image prediction
- Deep Learning model using CNN
- Fast API response using FastAPI
- Image preprocessing pipeline
- Easy deployment ready
- Clean UI for testing predictions

---

# Tech Stack

## Machine Learning
- TensorFlow
- Keras
- NumPy

## Backend
- FastAPI
- Uvicorn

## Frontend
- HTML
- Jinja Templates

## Deployment
- Render

---

# Model Architecture

The classifier is based on a **Convolutional Neural Network (CNN)** consisting of:

- Convolution Layers
- Max Pooling Layers
- Dropout for regularization
- Fully Connected Dense Layers
- Sigmoid output layer for binary classification

Prediction logic:

```
Score > 0.5 → Real Image
Score ≤ 0.5 → Fake Image
```

---

# Dataset

The dataset consists of two classes:

```
Real Images
Fake / AI Generated Images
```

Images were resized and normalized before training.

## Preprocessing Steps

- Resize images to **256 × 256**
- Normalize pixel values to **0–1**
- Apply data augmentation:
  - Random flip
  - Random rotation
  - Random zoom

---

# Project Structure

```
Real_Fake_img_Classification
│
├── app.py                 # FastAPI application
├── model.keras            # Trained CNN model
├── requirements.txt       # Project dependencies
├── runtime.txt            # Python version for deployment
│
├── templates/
│      └── index.html      # Web UI
│
├── static/
│      └── style.css       # UI styling
│
└── README.md
```

---

# Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/Real_Fake_img_Classification.git
```

Navigate to the project directory:

```bash
cd Real_Fake_img_Classification
```

Create virtual environment:

```bash
python -m venv myenv
```

Activate environment:

Windows

```bash
myenv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Running the Application

Start the FastAPI server:

```bash
uvicorn app:app --reload
```

Open in browser:

```
http://127.0.0.1:8000
```

API documentation:

```
http://127.0.0.1:8000/docs
```

---

# How Prediction Works

1. User uploads an image  
2. Image is preprocessed  
3. Image is passed to the trained CNN model  
4. Model outputs prediction probability  
5. Result displayed as:

```
Real Image
or
Fake Image
```

---

# Deployment

The project is deployed using **Render**.

Deployment includes:

- Python runtime configuration
- Dependency installation
- Running FastAPI server with Uvicorn

---

# Future Improvements

- Improve model accuracy with larger datasets
- Add Grad-CAM visualization
- Support multiple image formats
- Add drag-and-drop upload feature
- Convert model to TensorFlow Lite for faster inference

---

# Author

**Prashant Banjare**

Machine Learning Enthusiast | Data Science Learner

---

# License

This project is open-source and available under the MIT License.
