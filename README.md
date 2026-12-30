<div align="center">
   

   
# 🎲 Expectation Decider — Student Exam Probability & Analytics

### Explore student performance across probability distributions, conditional analysis, Bayes' theorem and visual insights

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-Scientific%20Computing-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557c?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-16A34A?style=for-the-badge)

[![Project Overview](https://img.shields.io/badge/Project%20Overview-View-1E5BFF?style=for-the-badge)](#-overview)
[![Key Insights](https://img.shields.io/badge/Key%20Insights-Explore-F59E0B?style=for-the-badge)](#-key-insights)
[![How to Use](https://img.shields.io/badge/How%20to%20Use-Guide-16A34A?style=for-the-badge)](#-how-to-open-and-use)

> 📊 An interactive **Python probability & data analytics project** designed to analyze student exam outcomes from a dataset of 1,000 students. It brings together data cleaning, basic and empirical probability, hypergeometric distribution, conditional probability, Bayes' theorem, descriptive statistics, and six visual plots in one structured script.

</div>

---

## 📑 Table of Contents

1. [Overview](#-overview)
2. [Problem Statement](#-problem-statement)
3. [Analysis Stages](#-analysis-stages)
4. [Key Features](#-key-features)
5. [Core Metrics & Formulas](#-core-metrics--formulas)
6. [Key Insights](#-key-insights)
7. [Visualizations Used](#-visualizations-used)
8. [Project Structure](#-project-structure)
9. [Tech Stack](#-tech-stack)
10. [How to Open and Use](#-how-to-open-and-use)
11. [Visual Preview](#-visual-preview)
12. [Author](#-author)

---

## 🔭 Overview

The **Expectation Decider Project** provides a consolidated statistical view of student performance (`expectation_decider_dataset_1000_students.csv`) through twelve structured stages:

- **Dataset Inspection & Cleaning** — loading 1,000 student records, removing null values, and standardizing exam results (`Pass` / `Fail`).
- **Basic & Empirical Probability** — computing the probability of passing and failing, and verifying total probability.
- **Hypergeometric Distribution** — estimating the expected number of passing students in a random sample of size $n = 10$ without replacement.
- **Conditional Probability & Independence** — analyzing the relationship between high study hours and passing results.
- **Bayes' Theorem** — applying prior and conditional assumptions to calculate the updated probability of passing.
- **Descriptive Statistics & Visualizations** — summarizing key academic metrics and generating six charts using Matplotlib.

## ❗ Problem Statement

Understanding what drives student exam success can be difficult when looking at raw spreadsheets of 1,000 rows. This project answers key statistical questions in one place:

- 🎯 What is the overall probability of a student passing or failing the final exam?
- 🔢 Out of a random sample of 10 students, how many are expected to pass?
- 📚 Does having high study hours (at or above the median) increase the probability of passing?
- ⚖️ Are *Passing the Exam* and *High Study Hours* independent or dependent events?
- 🔮 Using Bayes' theorem, what is the updated probability of passing given high study hours?
- 📈 How are study hours, attendance, and previous test scores distributed across students?

---

## 📊 Analysis Stages

### 1. Dataset Information & Cleaning

Loads `expectation_decider_dataset_1000_students.csv` using `pathlib` and `pandas`, inspects the structure, removes missing values (`dropna()`), and standardizes `final_exam_pass` to `Pass` and `Fail`.

### 2. Basic & Empirical Probability

Counts total, passed, and failed students, computes $P(\text{Pass})$ and $P(\text{Fail})$, and verifies that $P(\text{Pass}) + P(\text{Fail}) = 1$.

### 3. Hypergeometric Distribution

Uses population size $N$, successful (passed) students $K$, and sample size $n = \min(10, N)$ to compute the expected value $E(X)$ and print $P(X = x)$ for $x = 0, 1, \dots, n$.

### 4. Venn Diagram & Conditional Probability

Defines event $A$ (*Passed*) and event $B$ (*High Study*: `study_hours >= median`), calculates their intersection, plots a Venn diagram using Matplotlib circles, and computes $P(\text{Pass} \mid \text{High Study})$.

### 5. Independence Test & Bayes' Theorem

Compares $P(A \cap B)$ with $P(A) \cdot P(B)$ using `np.isclose()` to check if events are independent or dependent, and applies Bayes' theorem with defined conditional probabilities ($P(\text{High} \mid \text{Pass}) = 0.70$, $P(\text{High} \mid \text{Fail}) = 0.40$, $P(\text{High}) = 0.60$).

### 6. Descriptive Statistics & Data Visualization

Outputs `.describe()` summary statistics for `study_hours`, `attendance`, and `previous_test_score`, followed by a 2×3 Matplotlib dashboard containing five statistical graphs (plus the separate Venn diagram figure).

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 🧹 Data Cleaning | Removes nulls and normalizes `final_exam_pass` labels |
| 🎲 Basic Probability | Computes exact pass/fail ratios and verifies probability sum |
| 📊 Hypergeometric Model | Calculates full distribution for a sample of 10 students |
| ⭕ Venn Diagram | Visually maps overlap between passing and high study hours |
| 🔗 Conditional & Bayes | Tests event independence and applies Bayes' theorem |
| 📋 Summary Statistics | Generates descriptive metrics for key numerical columns |
| 📈 5-in-1 Visual Dashboard | Displays bar, histogram, scatter, and pie charts together |

## 💰 Core Metrics & Formulas

| Concept | Mathematical Formula |
|---|---|
| Basic Probability | $P(\text{Pass}) = \frac{\text{Passed Students}}{\text{Total Students}}$ |
| Expected Value (Hypergeometric) | $E(X) = n \cdot \frac{K}{N}$ |
| Hypergeometric PMF | $P(X = x) = \frac{\binom{K}{x}\binom{N-K}{n-x}}{\binom{N}{n}}$ |
| Conditional Probability | $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$ |
| Independence Check | $P(A \cap B) = P(A) \cdot P(B)$ |
| Bayes' Theorem | $P(\text{Pass} \mid \text{High}) = \frac{P(\text{High} \mid \text{Pass}) \cdot P(\text{Pass})}{P(\text{High})}$ |

---

## 🏆 Key Insights

- **Clean Pipeline:** Ensures only valid `Pass`/`Fail` records without missing values are analyzed.
- **Sampling Expectations:** Quantifies the exact likelihood of seeing any specific number of passing students in a group of 10.
- **Study Impact:** Measures how high study hours ($\ge$ median) relate to exam success and tests statistical independence.
- **Multi-Variable View:** Helps visualize distributions of attendance, study hours, and their scatter relationship with previous test scores.

## 📊 Visualizations Used

| Visualization | Purpose |
|---|---|
| **Venn Diagram** | Show overlap between *Passed* and *High Study* students |
| **Bar Chart** | Compare total counts of *Passed* vs. *Failed* students |
| **Histogram (Study Hours)** | Display distribution of student study hours |
| **Histogram (Attendance)** | Display distribution of student attendance |
| **Scatter Plot** | Analyze relationship between *Study Hours* and *Previous Test Score* |
| **Pie Chart** | Show percentage breakdown of *Passed* vs. *Failed* students |

## 📁 Project Structure

```text
Expectation-Decider-Project/
│
├── expectation_decider_dataset_1000_students.csv   # Input dataset (1,000 students)
├── exetension decider.py.py                        # Main Python analysis script
└── README.md                                       # Project documentation
```

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| **Python 3.8+** | Core programming language |
| **Pandas** | Loading, cleaning, and summarizing CSV data |
| **NumPy** | Numerical checks (`np.isclose`) and array operations |
| **Matplotlib** | Creating the Venn diagram and 5-chart dashboard |
| **Pathlib & Math** | Safe file path resolution and combinatorics (`math.comb`) |

## ▶️ How to Open and Use

1. Install the required Python libraries:
   ```bash
   pip install pandas numpy matplotlib
   ```
2. Place `exetension decider.py.py` and `expectation_decider_dataset_1000_students.csv` in the **same folder**.
3. Open your terminal or command prompt inside that folder and run:
   ```bash
   python "exetension decider.py.py"
   ```
4. View the step-by-step statistical outputs printed in the console and explore the generated Matplotlib chart windows.

## 🖼️ Visual Preview

<details>
<summary><b>Click to expand chart placeholders</b></summary>

*Run the script to generate and save your screenshots into an `images/` folder, then add them here:*

- `images/venn-diagram.png` — Venn Diagram: Pass and High Study
- `images/dashboard-graphs.png` — 5-in-1 Statistical Dashboard (Bar, Histograms, Scatter, Pie)

</details>

---

## 👨‍💻 Author

**Name:** Pransu Patel  
**Project:** Expectation Decider Project  
**Tools:** Python, Pandas, NumPy, Matplotlib  
**Purpose:** Probability analysis, statistical modeling, and data visualization

<div align="center">

Made with 💙 using **Python**

⭐ If you find this project useful, consider giving the repository a star! ⭐

</div>

https://drive.google.com/file/d/1BcIo7xXWmJBPbs0ChLNbBW4_vOEvtMKD/view?usp=drive_link
