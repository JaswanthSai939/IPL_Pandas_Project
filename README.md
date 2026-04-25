# 🏏 IPL Data Analysis using Pandas

This study focuses on analyzing an IPL (Indian Premier League) ball-by-ball dataset using the Pandas library in Python. It demonstrates fundamental data analysis operations such as data loading, inspection, filtering, and statistical summary.

---

## Objectives

* Load and explore the IPL dataset
* Perform basic data inspection using Pandas
* Apply filtering techniques on real-world data
* Generate statistical summaries for analysis

---

## Technologies Used

* Python
* Pandas

---

## Project Structure

```
IPL_Pandas_Project/
│
├── venv/                  # Virtual environment (ignored)
├── .env                   # Environment file (ignored)
├── .gitignore             # Git ignore file
├── filtered_output.csv    # Output file (ignored in Git)
├── IPL.csv                # Dataset
├── main.py                # Main Python script
├── README.md              # Project documentation
└── requirements.txt       # Dependencies
```

## Dataset

The dataset is not included in this repository due to GitHub file size limits.

You can download the dataset from:
- Kaggle IPL Dataset

After downloading, place the file in the project folder:


## Features Implemented

### Data Loading

* Dataset loaded using Pandas:

  ```python
  pd.read_csv("IPL.csv", low_memory=False)
  ```

---

### Data Inspection

* `head()` → View first 5 rows
* `tail()` → View last 5 rows
* `columns` → Display all column names

---

### Statistical Summary

* `describe()` → Provides:

  * Mean
  * Minimum
  * Maximum
  * Standard deviation

---

### Data Filtering

#### Filter by Batting Team

* Example: Mumbai Indians matches

#### Filter by Season

* Example: Matches from 2019

#### Multiple Conditions

* Example:

  * Mumbai Indians matches in 2019

---

### Output Generation

* Filtered results are saved as:

```
filtered_output.csv
```

---

## How to Run the Project

### Step 1: Activate Virtual Environment

```
venv\Scripts\activate
```

### Step 2: Install Dependencies

```
pip install -r requirements.txt
```

### Step 3: Run the Script

```
python main.py
```

---
