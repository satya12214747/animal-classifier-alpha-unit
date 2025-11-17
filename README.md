# 🐾 **Animal Image Classification System — Team Alpha Unit**

### **Deep Learning Based Multi-Class Animal Classifier (EfficientNet-B0)**

Mentor: **Dr. Premanand Sahu**

---

## 📌 **Project Overview**

This project aims to build a highly accurate **Animal Image Classification System** capable of identifying **10 different animal species** from raw images.
Using the power of **Transfer Learning (EfficientNet-B0)** and **TensorFlow**, the model achieves exceptional performance:

### ⭐ **Final Validation Accuracy: 98%+**

### ⭐ **Per-class Accuracy: 95–100%**

### ⭐ **AUC Score: ~1.0 for all classes**

### ⭐ **Robust Streamlit Web App Deployment**

This project supports smooth classification even for noisy, real-world images with high confidence.

---

## 📸 **Target Animal Classes**

The system can classify the following:

* **cane** (dog)
* **cavallo** (horse)
* **elefante** (elephant)
* **farfalla** (butterfly)
* **gallina** (hen)
* **gatto** (cat)
* **mucca** (cow)
* **pecora** (sheep)
* **ragno** (spider)
* **scoiattolo** (squirrel)

These classes are mapped using `class_to_idx.json` for accurate prediction decoding.

---

## 🧠 **Model Architecture**

The classifier is built using:

### ✔ **EfficientNet-B0 (Pretrained on ImageNet)**

Used as the base feature extractor, giving:

* High accuracy
* Lightweight model
* Fast inference

### ✔ **Fine-tuning Strategy**

Training is done in two phases:

#### **Phase 1: Freeze base layers**

* Train only the classification head
* Learning rate = 1e-3
* Epochs = 15

#### **Phase 2: Unfreeze top layers**

* Fine-tune last 50 EfficientNet layers
* Learning rate = 1e-5
* Epochs = 10

This 2-step process boosts accuracy while preventing overfitting.

---

## 📊 **Model Performance**

### **✔ Training & Validation Curves (Loss & Accuracy)**

Smooth convergence with stable learning.

### **✔ Per-Class Accuracy Table**

Most classes score above **97–99% accuracy**.

### **✔ Confusion Matrix**

Very low misclassification.

### **✔ ROC Curves (AUC = 1.0)**

Near-perfect separation for all 10 classes.

This demonstrates that the model is production-ready.

---

## 🚀 **Web App Deployment (Streamlit)**

A full interactive web app is built using **Streamlit**.

### Key Features:

* Upload any JPG/PNG image
* Automatic preprocessing
* EfficientNet prediction
* Displays:

  * Predicted Animal Name
  * Confidence Score
  * Uploaded Image
* Fast and reliable (even with large models via Google Drive)

### How the app loads the model:

Because GitHub restricts file uploads >25MB,
the `.keras` model and `class_to_idx.json` are stored in **Google Drive** and downloaded dynamically using:

```python
MODEL_URL = "https://drive.google.com/uc?export=download&id=..."
CLASS_MAP_URL = "https://drive.google.com/uc?export=download&id=..."
```

---

## 🧾 **Project Structure**

```
animal-classifier-alpha-unit/
│── app.py                # Streamlit app
│── requirements.txt      # Python dependencies
│── README.md             # Project documentation (this file)
│── (model + json hosted on Google Drive)
```

---

## 💻 **Technologies Used**

### **Machine Learning**

* TensorFlow / Keras
* EfficientNet-B0
* NumPy
* Matplotlib
* Scikit-Learn

### **Web Deployment**

* **Streamlit**
* Google Drive (external model hosting)

---

## 👨‍💻 **Team Members — Team Alpha Unit**

* **Satya Prakash**
* **Anjali Kumari**
* **Maika**
* **Prince**
* **Maaz Zama**
* **Rajeev Kumar**

---

## 🧑‍🏫 **Mentor**

**Dr. Premanand Sahu**

---

## 🎯 **Future Scope**

The project can be extended into a complete wildlife monitoring system:

* 🐘 **Poaching detection using camera trap feeds**
* 🔥 **Wildfire prediction using satellite images**
* 🎥 **Real-time animal detection using YOLO**
* 🛰 **Drone-based animal movement tracking**

This model becomes the base for all further intelligent wildlife AI modules.

---

## 🏁 **Conclusion**

This project successfully demonstrates:

* High-accuracy animal image classification
* Deep learning fine-tuning methods
* Visualization and evaluation of ML results
* Professional deployment using Streamlit
* Scalable architecture with external model hosting

This is a complete **end-to-end AI project**, ready for academic submission and real-world deployment.

