\# 🧬 Breast Cancer Prediction using Machine Learning



\## 📌 Project Overview



This project is an end-to-end machine learning application developed to predict whether a breast tumor is \*\*malignant (cancerous)\*\* or \*\*benign (non-cancerous)\*\* based on medical diagnostic features.



As a \*\*beginner in data science with a biotechnology background\*\*, I built this project independently to understand how machine learning can be applied in real-world healthcare problems.



\---



\## 🎯 Objective



The main goal of this project is to:



\* Learn how to work with real medical datasets

\* Apply machine learning for disease prediction

\* Build a complete pipeline from data → model → prediction → web app



\---



\## 📊 Dataset Information



I used a publicly available dataset commonly used in healthcare machine learning:



\* Breast Cancer Wisconsin Dataset



\### Dataset contains:



\* 569 patient samples

\* 30 numerical features (e.g., radius, texture, smoothness)

\* Target variable:



&#x20; \* \*\*M (Malignant) → Cancer\*\*

&#x20; \* \*\*B (Benign) → No Cancer\*\*



\---



\## 🧠 Technologies Used



\* \*\*Python\*\*

\* \*\*Pandas \& NumPy\*\* → Data processing

\* \*\*Scikit-learn\*\* → Machine Learning

\* \*\*Matplotlib \& Seaborn\*\* → Visualization

\* \*\*Streamlit\*\* → Web application



\---



\## ⚙️ Project Workflow



\### 1. Data Loading



\* Loaded dataset using pandas

\* Inspected structure using `.head()` and `.info()`



\### 2. Data Cleaning



\* Removed unnecessary columns (`id`, empty columns)

\* Converted categorical values:



&#x20; \* M → 0

&#x20; \* B → 1



\### 3. Feature \& Target Separation



\* Features (X): medical measurements

\* Target (y): diagnosis



\### 4. Model Training



\* Used \*\*Random Forest Classifier\*\*

\* Split dataset:



&#x20; \* 80% training

&#x20; \* 20% testing



\### 5. Model Evaluation



\* Accuracy score

\* Confusion matrix

\* Classification report



\### 6. Visualization



\* Feature importance graph

\* Correlation heatmap

\* Diagnosis distribution



\### 7. Deployment



\* Built interactive web app using Streamlit

\* Users can input values and get predictions



\---



\## 📁 Project Structure



```

breast-cancer-ml/

│

├── data/                # Dataset

├── src/                 # Training code

├── models/              # Saved model

├── app/                 # Streamlit app

├── requirements.txt     # Dependencies

└── README.md            # Project documentation

```



\---



\## 🚀 How to Run This Project



\### Step 1: Install dependencies



```

pip install -r requirements.txt

```



\### Step 2: Train the model



```

python src/train.py

```



\### Step 3: Run the web app



```

cd app

streamlit run app.py

```



\---



\## 📈 Results



\* Achieved approximately \*\*95% accuracy\*\* using Random Forest

\* Model performs well in distinguishing between malignant and benign cases



\---



\## 🧠 Key Concepts Learned



Through this project, I learned:



\* Data preprocessing and cleaning

\* Supervised learning (classification)

\* Model evaluation techniques

\* Feature importance analysis

\* Building simple ML web apps



\---



\## 💡 Challenges Faced



\* Understanding dataset structure

\* Fixing errors like missing modules and imports

\* Learning how to structure a full project

\* Debugging model and environment issues



These challenges helped me improve my problem-solving skills.



\---



\## 🔮 Future Improvements



\* Add more advanced models (XGBoost, Neural Networks)

\* Improve UI with better design

\* Use real-time hospital datasets

\* Deploy application online



\---



\## 🙋 About Me



I am a biotechnology graduate exploring data science and its applications in healthcare. This project reflects my ability to \*\*learn independently, apply concepts, and build real-world solutions\*\*.



\---



\## ⭐ Conclusion



This project demonstrates how machine learning can be used in early disease detection and highlights my foundational skills in data science and healthcare analytics.



\---



