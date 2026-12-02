# ♻️ BinSight AI – Intelligent Waste Classification System

**AI-powered waste classification for smarter and more responsible waste disposal.**

BinSight AI is a deep learning-based web application that identifies different types of waste from uploaded images and provides appropriate disposal recommendations. It aims to make waste segregation easier by helping users understand how waste should be classified and disposed of.

The application uses a trained image classification model integrated with a Flask web interface to deliver predictions, confidence scores, disposal tips, and environmental impact information.

---

## 🌍 Problem Statement

Improper waste segregation is one of the major challenges affecting waste management and the environment. People often struggle to identify the correct category for different waste materials, which can lead to incorrect disposal, recycling difficulties, and environmental pollution.

**BinSight AI addresses this problem using image classification and intelligent disposal guidance.**

## ✨ Key Features

- **AI-Powered Waste Classification:** Upload an image and identify its waste category using a trained deep learning model.
- **Four Waste Categories:** Classifies waste into:
  - 🌱 Biodegradable
  - ♻️ Recyclable
  - 🚯 Non-Recyclable
  - ☣️ Hazardous
- **Prediction Confidence:** Displays the model's confidence score for its prediction.
- **Smart Disposal Recommendations:** Provides disposal tips based on the predicted category.
- **Environmental Impact Information:** Explains the potential impact of improper waste disposal.
- **User Authentication:** Includes user registration, login, and logout functionality.
- **Prediction History:** Maintains a history of predictions for individual users.
- **History Management:** Allows users to view and clear their prediction history.
- **Automatic Model Download:** Downloads the trained model from Hugging Face when it is not available locally.

## 🖥️ Application Screenshots

Add your actual application screenshots in a `screenshots/` folder and use the following structure:

| Feature | Screenshot |
|---|---|
| Login Page | `screenshots/login.png` |
| Signup Page | `screenshots/signup.png` |
| Home / Upload Page | `screenshots/home.png` |
| Waste Prediction Result | `screenshots/prediction.png` |
| Prediction History | `screenshots/history.png` |

<!-- Replace this section with actual screenshots once added to the repository. -->

## 🧠 Machine Learning Approach

BinSight AI uses a trained deep learning image classification model to recognize waste categories from uploaded images.

### Image Processing Pipeline

1. User uploads a waste image.
2. The application reads the uploaded image.
3. OpenCV processes the image.
4. The image is resized to **224 × 224 pixels**.
5. The image is converted into RGB format.
6. Pixel values are normalized to the range 0–1.
7. The processed image is passed to the trained model.
8. The model predicts the waste category.
9. The application displays the prediction, confidence score, and disposal recommendations.

### Model Information

| Parameter | Details |
|---|---|
| Model Type | Deep Learning Image Classifier |
| Model File | `waste_model_4class.h5` |
| Input Image Size | 224 × 224 |
| Input Format | RGB |
| Preprocessing | Resizing and normalization |
| Output Classes | 4 waste categories |
| Framework | TensorFlow / Keras |

### Trained Model Hosting

The trained model is hosted separately on Hugging Face to keep the GitHub repository lightweight.

**Model Repository:**  
https://huggingface.co/ArchanaNagaraj/binsight-ai-waste-classifier

The application automatically downloads the model on its first run if the model file is not present locally. Once downloaded, it is reused from local storage.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend | Flask |
| Machine Learning | TensorFlow, Keras |
| Image Processing | OpenCV |
| Numerical Computing | NumPy |
| Frontend | HTML, CSS, JavaScript |
| Data Storage | JSON |
| Model Hosting | Hugging Face |
| Version Control | Git and GitHub |

## 📂 Project Structure

```text
BinSight-AI/
│
├── app.py
├── classes.json
├── requirements.txt
├── .gitignore
├── README.md
│
├── templates/
│   ├── login.html
│   ├── signup.html
│   ├── index.html
│   └── ...
│
├── static/
│   ├── css/
│   ├── js/
│   ├── images/
│   └── ...
│
├── screenshots/
│   ├── login.png
│   ├── signup.png
│   ├── home.png
│   ├── prediction.png
│   └── history.png
│
└── [Training scripts and supporting files]
```

*Note: The structure above is illustrative. Adjust the filenames and folders to match the actual repository.*

## ⚙️ Installation and Setup

Follow these steps to run BinSight AI locally.

### 1. Clone the Repository

```bash
git clone https://github.com/ArchanaAN2353/BinSight-AI.git
```

### 2. Navigate to the Project Directory

```bash
cd BinSight-AI
```

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
python app.py
```

### 6. Open in Your Browser

Visit:

```text
http://127.0.0.1:5000
```

**Important:** On the first run, the application automatically downloads `waste_model_4class.h5` from Hugging Face if it is not already available locally. An active internet connection is required for this initial download.

## 🔐 User Authentication and Data Handling

BinSight AI includes basic user authentication and user-specific prediction history.

- Users can register and log in.
- Passwords are hashed before being stored.
- Prediction history is associated with individual users.
- Users can view and clear their saved history.

The current implementation uses JSON-based storage for user and history data. It is intended as a project demonstration rather than a production-grade authentication or database system.

## 🚀 Future Enhancements

- Deploy the application on a cloud hosting platform.
- Integrate a persistent database for user accounts and prediction history.
- Improve model performance using a larger and more diverse dataset.
- Add support for real-time camera-based waste detection.
- Introduce multilingual disposal recommendations.
- Develop a mobile-friendly application.
- Add analytics to visualize waste classification trends.

## 🎯 Project Objective

The goal of BinSight AI is to combine artificial intelligence with practical environmental awareness. By making waste identification and disposal guidance more accessible, the project demonstrates how machine learning can be applied to real-world sustainability challenges.

## 👩‍💻 Developed By

**Archana A N**

Computer Science and Engineering – Artificial Intelligence and Machine Learning

GitHub: [@ArchanaAN2353](https://github.com/ArchanaAN2353)

---

*BinSight AI – See the waste. Sort it right. Make a difference.* ♻️
