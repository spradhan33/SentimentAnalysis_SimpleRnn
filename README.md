# 🎬 IMDB Movie Review Sentiment Analysis using Simple RNN

This project implements a **Sentiment Analysis system** for movie reviews using a **Simple Recurrent Neural Network (RNN)** trained on the **IMDB dataset**. The model predicts whether a given movie review expresses a **Positive**, **Negative**, or **Neutral** sentiment based on confidence thresholds. An interactive **Streamlit web application** is provided for real-time testing.

---

## 📌 Project Overview

* **Dataset**: IMDB Movie Reviews (Keras built-in dataset)
* **Model**: Simple RNN (Recurrent Neural Network)
* **Task**: Sentiment Analysis (Binary classification with confidence-based Neutral output)
* **Interface**: Streamlit Web App

The IMDB dataset contains only **Positive (1)** and **Negative (0)** labels. A **Neutral** category is introduced at prediction time to represent uncertainty when the model confidence is not strong.

---

## ✨ Features

* Simple RNN model trained on IMDB reviews
* Probability-based sentiment prediction
* Confidence-based classification:

  * Positive 😊
  * Negative 😞
  * Neutral 😐 (uncertain predictions)
* Interactive Streamlit user interface
* Easy-to-run local setup

---

## 🛠️ Technologies Used

* Python 3
* TensorFlow / Keras
* NumPy
* Streamlit
* Jupyter Notebook

---

## 📂 Project Structure

```
RNN/Project1/
├── app.py                      # Streamlit application
├── simple_rnn_imdb_model.h5    # Trained Simple RNN model
├── simpleRnn.ipynb             # Model training & testing notebook
├── requirements.txt            # Project dependencies
└── README.md                   # Project documentation
```

---

## ▶️ How to Run the Project

### 1️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 2️⃣ Run the Streamlit App

```bash
streamlit run app.py
```

The app will open in your browser at:

```
http://localhost:8501
```

---

## 🧪 Example Inputs to Test

**Positive Reviews**

```
this movie was excellent and amazing
i loved the film and the acting was great
```

**Negative Reviews**

```
this movie was terrible and boring
i hated this movie completely
```

**Neutral / Uncertain Reviews**

```
the movie is not good
it was average and slow
```

---

## 📊 Sentiment Decision Logic

The model outputs a probability score between **0 and 1**.

```text
Score > 0.6   → Positive
Score < 0.4   → Negative
Else          → Neutral
```

The **Neutral** class is not part of the IMDB dataset; it is introduced to avoid forced classification when the model confidence is low.

---

## ⚠️ Limitations

* Simple RNNs have difficulty handling **negation** (e.g., "not good")
* Limited vocabulary (top 1000 words)
* Binary dataset (no true neutral class)

These limitations can be improved by using **LSTM/GRU models** or increasing vocabulary size.

---

## 🎓 Academic Note

This project is suitable for:

* ANN / Deep Learning coursework
* Mini projects
* Viva and lab demonstrations

It demonstrates both **model implementation** and **practical interpretation of machine learning predictions**.

---

## 👤 Author

**Satyabrata Pradhan**
B.Tech – Computer Science & Engineering

---

## 📌 Future Improvements

* Upgrade model to LSTM / GRU
* Deploy on Streamlit Cloud
* Add confusion matrix & accuracy visualization
* Improve text preprocessing

---

⭐ If you find this project useful, feel free to star the repository!
