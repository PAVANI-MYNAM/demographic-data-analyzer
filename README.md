# Demographic Data Analyzer

## 📌 Project Overview

This project is part of the **freeCodeCamp Data Analysis with Python Certification**.

The objective is to analyze demographic data extracted from the 1994 U.S. Census database using **Python** and **Pandas**. The program answers several statistical questions related to education, income, race, occupation, and working hours.

---

## 📊 Dataset

The project uses the **Adult Census Income Dataset** from the UCI Machine Learning Repository.

- Records: 32,561
- Features: 15
- Target Variable: Salary (`<=50K` or `>50K`)

Dataset Source:
https://archive.ics.uci.edu/dataset/2/adult

---

## 🛠️ Technologies Used

- Python
- Pandas

---

## 📈 Analysis Performed

The program calculates:

- Number of people belonging to each race
- Average age of men
- Percentage of people with a Bachelor's degree
- Percentage of people with advanced education earning more than \$50K
- Percentage of people without advanced education earning more than \$50K
- Minimum working hours per week
- Percentage of high earners among people working the minimum hours
- Country with the highest percentage of people earning more than \$50K
- Most popular occupation for people earning more than \$50K in India

---

## 📂 Project Structure

```
demographic-data-analyzer/
│── adult.data
│── demographic_data_analyzer.py
│── main.py
│── README.md
│── requirements.txt
```

---

## ▶️ How to Run

1. Clone the repository

```bash
git clone https://github.com/your-username/demographic-data-analyzer.git
```

2. Navigate to the project directory

```bash
cd demographic-data-analyzer
```

3. Install the required package

```bash
pip install -r requirements.txt
```

4. Run the project

```bash
python main.py
```

---

## ✅ Sample Output

```python
{
 'average_age_men': 39.4,
 'percentage_bachelors': 16.4,
 'higher_education_rich': 46.5,
 'lower_education_rich': 17.4,
 'min_work_hours': 1,
 'rich_percentage': 10.0,
 'highest_earning_country': 'Iran',
 'highest_earning_country_percentage': 41.9,
 'top_IN_occupation': 'Prof-specialty'
}
```

---

## 🎯 Learning Outcomes

- Data loading using Pandas
- Data filtering and indexing
- GroupBy operations
- Aggregation functions
- Percentage calculations
- Working with categorical data
- Data analysis using Python

---


