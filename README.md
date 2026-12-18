# Student Data Analysis Using Pandas and NumPy

A beginner-friendly Data Science project that demonstrates how to load, clean, explore, and summarize student data using Python libraries.

## About the Project
This project uses **Pandas** for working with tabular data and **NumPy** for numerical calculations. It reads a CSV dataset, checks its structure, handles missing values, and calculates useful student-performance statistics.

## Features
- Load student records from a CSV file
- Display rows, columns, data types, and dataset information
- Check and handle missing values
- Calculate average, minimum, maximum, and standard deviation of marks
- Create a performance category for each student
- Save the cleaned dataset as `cleaned_students.csv`

## Libraries Used
- Python
- Pandas
- NumPy

## Project Structure
```text
Pandas_NumPy_Student_Analysis/
├── README.md
├── student_analysis.py
├── students.csv
├── requirements.txt
└── project_preview.png
```

## How to Run

### 1. Install Python libraries
```bash
pip install -r requirements.txt
```

### 2. Run the project
Keep `students.csv` and `student_analysis.py` in the same folder, then run:
```bash
python student_analysis.py
```

You can also upload the CSV and run the notebook cells in Google Colab or Jupyter Notebook.

## Sample Output
The program displays:
- Dataset preview and information
- Missing-value summary
- Average, highest, and lowest marks
- Student performance categories

It also creates `cleaned_students.csv`.

## Dataset
The included `students.csv` is a small sample dataset created for learning and demonstration. You can replace it with your own dataset using the same column names:
`Student_ID, Name, Age, Math, Science, English`

## Conclusion
This project provides practical experience with Pandas and NumPy and builds a foundation for data cleaning and exploratory data analysis.

---
**Project:** Student Data Analysis Using Python Libraries  
**Tools:** Python, Pandas, NumPy, VS Code / Google Colab
