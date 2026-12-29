# Week 1 — Work Log

## W1D1 — Python Foundations for ML

### Tasks Completed
- Practised Python variables and data types.
- Worked with lists, dictionaries and functions.
- Implemented Min-Max normalisation.
- Created 1D, 2D and 3D NumPy arrays.
- Explored NumPy data types and vectorised operations.
- Practised broadcasting and matrix multiplication.
- Calculated mean, standard deviation and correlation.
- Visualised a correlation matrix using Seaborn.

### Dataset Used
Iris dataset from scikit-learn.

### Key Learning Outcomes
- Understanding multidimensional arrays.
- Performing numerical operations without explicit loops.
- Understanding broadcasting and matrix multiplication.
- Interpreting descriptive statistics and correlations.

### CIA Interaction

**Question:**
Why are vectorised NumPy operations generally faster than
traditional Python loops, and why is this important in deep learning?

**Insight:**
NumPy uses optimised compiled operations to reduce Python
loop overhead. This improves the efficiency of numerical
computations, particularly when working with large datasets
and neural network operations.

### Deliverable
- notebooks/week1/W1D1_python_numpy.ipynb

### Status
Completed

## W1D2 — Pandas and Data Manipulation

### Tasks Completed
- Loaded the Indian Census 2011 dataset using Pandas.
- Explored dataset dimensions, column names and data types.
- Created a derived Literacy_Percentage feature.
- Practised filtering, sorting and selecting data.
- Performed grouping and aggregation using groupby().
- Practised merging datasets and creating pivot tables.
- Exported processed data to CSV and Parquet formats.
- Verified data integrity after reloading the exported files.

### Dataset Used
Indian Census 2011 dataset.

### Key Learning Outcomes
- Understanding DataFrames and Series.
- Performing data cleaning and feature engineering.
- Aggregating and summarising data.
- Understanding the differences between merge, join and concat.
- Comparing CSV and Parquet storage formats.

### CIA Interaction

**Question:**
What is the difference between merge(), join() and concat() in Pandas?

**Insight:**
Merge combines datasets using matching keys, join primarily combines datasets using their indexes, and concat combines DataFrames along rows or columns. These operations are important for preparing structured datasets for machine learning.

### Deliverable
- notebooks/week1/W1D2_pandas.ipynb

### Status
Completed



## W2D2 — Data Cleaning

- Kept the raw wine quality dataset unchanged.
- Removed 937 exact duplicate rows from a working copy, reducing the dataset from 4,898 to 3,961 rows.
- Confirmed the cleaned dataset has no missing values.
- Used deduplication to prevent identical rows from appearing in both training and test sets. The original data does not establish whether the repeats were recording errors.
- Tracked the cleaned CSV with DVC and pushed it to the remote.
