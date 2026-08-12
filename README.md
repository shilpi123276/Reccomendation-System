# 🎬 Movie Recommendation System

## 📌 Project Description

The **Movie Recommendation System** is an AI/ML-based application that recommends movies to users based on the similarity between movies.

This project uses **Content-Based Filtering**, **TF-IDF Vectorization**, and **Cosine Similarity** to analyze movie genres and descriptions and recommend movies similar to the movie selected by the user.

A simple and interactive **Streamlit web interface** is used to make the application easy to use.

---

## 🚀 Features

* 🎬 Movie recommendations
* 🤖 Machine learning-based recommendation
* 🔎 Search movies by name
* 📊 Similarity score
* 🎯 Content-Based Filtering
* 🌐 Interactive Streamlit interface
* 📚 Movie dataset
* ⚡ Fast recommendations

---

## 🛠️ Technologies Used

* **Python**
* **Pandas**
* **Scikit-learn**
* **Streamlit**
* **TF-IDF Vectorization**
* **Cosine Similarity**

---

## 📂 Project Structure

```text
Movie-Recommendation-System/
│
├── app.py
├── recommendation.py
├── movies.csv
├── requirements.txt
└── README.md
```

---

## 🧠 How the Project Works

The recommendation system follows these steps:

```text
Movie Dataset
      ↓
Genre + Description
      ↓
TF-IDF Vectorization
      ↓
Numerical Movie Vectors
      ↓
Cosine Similarity
      ↓
Find Similar Movies
      ↓
Display Recommendations
```

### 1. Load Dataset

The movie information is stored in `movies.csv`.

The dataset contains:

* Movie title
* Genre
* Description

### 2. Feature Extraction

The genre and description of each movie are combined to create movie features.

### 3. TF-IDF Vectorization

TF-IDF converts the text information into numerical vectors that can be processed by the machine-learning algorithm.

### 4. Cosine Similarity

Cosine Similarity calculates how similar one movie is to other movies.

### 5. Recommendation

The movies with the highest similarity scores are displayed as recommendations.

---

## ⚙️ Installation

### Step 1: Install Python

Make sure Python is installed on your computer.

Check the Python version:

```bash
python --version
```

### Step 2: Install Required Libraries

Run:

```bash
pip install -r requirements.txt
```

Or:

```bash
python -m pip install streamlit pandas scikit-learn
```

---

## ▶️ How to Run

Open the project folder in VS Code.

Open the terminal and run:

```bash
streamlit run app.py
```

The Streamlit application will open in your web browser.

---

## 🎥 Example

Enter a movie name such as:

```text
Iron Man
```

The system analyzes its genre and description and recommends similar movies.

Example:

```text
🎥 Avengers Endgame
Genre: Action Adventure Sci-Fi

🎥 Spider-Man
Genre: Action Adventure Sci-Fi

🎥 Captain America
Genre: Action Adventure Sci-Fi
```

---

## 🎯 Machine Learning Concept

### Content-Based Filtering

Content-Based Filtering recommends items based on the characteristics of an item that the user already likes.

For this project, the system uses:

```text
Movie Genre
+
Movie Description
```

to determine movie similarity.

### TF-IDF

**TF-IDF (Term Frequency-Inverse Document Frequency)** converts text into numerical values based on the importance of words.

### Cosine Similarity

Cosine Similarity measures the similarity between two numerical vectors.

A higher similarity score means the movies have more similar features.

---

## 📚 Learning Outcomes

Through this project, I learned:

* Python programming
* Machine Learning fundamentals
* Recommendation systems
* Content-Based Filtering
* TF-IDF
* Cosine Similarity
* Pandas
* Scikit-learn
* Streamlit
* Basic Natural Language Processing

---

## ⚠️ Limitations

The current system recommends movies based mainly on movie content.

It does not currently consider:

* User ratings
* Watch history
* Individual user preferences
* Similar users

---

## 🔮 Future Improvements

The project can be improved by adding:

* 👤 User login
* ⭐ Movie ratings
* 📺 Watch history
* 🎯 Personalized recommendations
* 🤝 Collaborative Filtering
* 🖼️ Movie posters
* 🗄️ Database integration
* 📊 Larger movie dataset
* 🧠 Advanced machine-learning models

---

## 👩‍💻 Author

**Shilpi Bajpai**

BCA Student

---

## ⭐ Project Purpose

This project was developed as a learning project to understand the fundamentals of **Artificial Intelligence, Machine Learning, and Recommendation Systems** using Python.
