# Unemployment Analysis with Python

## Project Overview

This project analyzes unemployment rate data using Python.

The goal of this project is to:
- Clean and process unemployment data
- Explore unemployment trends
- Visualize unemployment patterns
- Analyze the impact of Covid-19
- Identify regional and seasonal unemployment changes

The project uses data analysis and visualization techniques to understand economic and social trends.

---

## Technologies Used

- Python
- Pandas
- Matplotlib
- Seaborn

---

## Dataset Information

The dataset contains unemployment statistics such as:
- Region
- Date
- Estimated Unemployment Rate
- Estimated Employment
- Labour Participation Rate
- Area Type (Urban/Rural)

Dataset Source:
Kaggle Unemployment in India Dataset

---

## Project Workflow

### 1. Data Loading
Loaded unemployment dataset using Pandas.

### 2. Data Cleaning
- Removed missing values
- Cleaned column names
- Converted date columns into datetime format

### 3. Data Exploration
- Viewed dataset structure
- Analyzed statistics
- Investigated unemployment trends

### 4. Data Visualization
Created:
- Bar charts
- Line plots
- Heatmaps
- Boxplots

### 5. Insight Generation
Analyzed:
- Covid-19 unemployment spikes
- Regional unemployment differences
- Urban vs Rural unemployment patterns

---

## Visualizations Included

### Unemployment Rate by Region
Shows which regions experienced higher unemployment rates.

### Unemployment Trend Over Time
Analyzes unemployment changes during Covid-19 period.

### Correlation Heatmap
Displays relationships between numerical features.

### Urban vs Rural Comparison
Compares unemployment distribution between areas.

---

## Key Insights

- Unemployment rates increased significantly during Covid-19.
- Certain regions consistently showed higher unemployment levels.
- Urban and rural unemployment patterns were different.
- Labour participation rate influenced unemployment trends.

---

## Project Structure

```plaintext
unemployment-analysis/
│
├── data/
│   └── unemployment.csv
│
├── unemployment_analysis.py
├── requirements.txt
└── README.md