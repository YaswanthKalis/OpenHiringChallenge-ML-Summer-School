# Data Literacy 

## 1. Overview
Data literacy involves understanding, interpreting and working with data. This assessment covers fundamental concepts related to datasets, data organisation and basic statistical analysis.

## 2. Understanding Datasets

A dataset is an organised collection of related information, usually represented in rows and columns.

Example:

| Student ID | Name | Age | Marks |
|---|---|---|---|
| 101 | Arun | 19 | 85 |
| 102 | Ravi | 20 | 90 |
| 103 | Priya | 19 | 78 |
| 104 | Kumar | 20 | 88 |

- Rows represent individual records.
- Columns represent attributes or features.
- Each cell contains an individual data value.

## 3. Types of Data

### Numerical Data
Data represented using numbers.

Examples:
- Age
- Marks
- Salary
- Temperature

### Categorical Data
Data represented using labels or categories.

Examples:
- Gender
- Department
- City
- Blood Group

## 4. Data Quality

Important data quality concepts:

- **Missing Values:** Data entries that are unavailable.
- **Duplicate Records:** Repeated entries in a dataset.
- **Outliers:** Values that differ significantly from other observations.
- **Inconsistent Data:** Data represented in different formats or standards.

## 5. Basic Statistical Concepts

Consider the values: 10, 20, 30, 40, 50.

| Statistical Measure | Result |
|---|---:|
| Mean | 30 |
| Median | 30 |
| Mode | No mode |
| Minimum | 10 |
| Maximum | 50 |
| Range | 40 |

## 6. Practical Data Analysis Using Python

```python
data = [10, 20, 30, 40, 50]

mean = sum(data) / len(data)

sorted_data = sorted(data)
median = sorted_data[len(data) // 2]

print("Dataset:", data)
print("Mean:", mean)
print("Median:", median)
print("Minimum:", min(data))
print("Maximum:", max(data))
print("Range:", max(data) - min(data))
```

### Expected Output

```text
Dataset: [10, 20, 30, 40, 50]
Mean: 30.0
Median: 30
Minimum: 10
Maximum: 50
Range: 40
```

## 7. Learning Outcomes

- Understood the basic structure of datasets.
- Identified numerical and categorical data.
- Learned common data quality issues.
- Practised basic statistical calculations.
- Explored simple data analysis using Python.

## 8. Conclusion

Understanding data organisation, quality and basic statistical measures provides an important foundation for further learning in data science and machine learning.
