# IEEE Format Project Report

## TITLE: Exploratory Data Analysis on Online Courses Dataset using Pandas

**Abstract** - With the exponential growth of online learning platforms, course selection and creator strategies have become data-driven. This paper details a beginner-friendly approach to Big Data Analytics by exploring a dataset of online courses. Using Python and the Pandas library, this project performs comprehensive data cleaning, filtering, sorting, aggregation, and visualization. The results establish relationships between course pricing, difficulty levels, and subscriber counts, providing valuable insights for both course creators and prospective students.

*Keywords - Big Data, Data Analytics, Python, Pandas, Exploratory Data Analysis (EDA)*

---

## I. INTRODUCTION
The abundance of online learning platforms (e.g., Udemy, Coursera) has led to an explosion of educational content. The problem is that creators may struggle to determine the ideal pricing and difficulty scope for a new course to maximize reach. The main objective of this study is to implement standard data extraction and transformation methods to find the fundamental characteristics of popular courses.

## II. METHODOLOGY
The project relies extensively on Python for its robust data manipulation ecosystems. 
### A. Dataset Description
The source dataset (`courses.csv`) includes features such as:
- `course_name`: Unique descriptor string.
- `subject`: Domain category.
- `price`: Floating/integer value representing the course fee.
- `subscribers`: Total count of enrolled individuals.
- `level`: Difficulty class index.
- `published_date`: Timestamp of market entry.

### B. Analytical Workflow
1. **Data Ingestion and Cleansing**: Null values and duplicate entries are mathematically dropped. Data is verified to prevent inaccurate statistical skewing.
2. **Filtering & Subsetting**: Strict mathematical bounding filters extract data frames where courses are free (`price == 0`) or focus on specialized topics like Python.
3. **Aggregation via GroupBy**: Analyzing total subscriber concentrations categorized by subject domain and course level.
4. **Data Visualization**: Matplotlib and Seaborn map insights spatially.

## III. IMPLEMENTATION
A singular Python program integrates Pandas logic to resolve the query dataset.
Key functions utilized:
- `pd.read_csv()` for data I/O.
- `df.dropna()` and `df.drop_duplicates()` for anomaly removal.
- Logical parsing operators (AND/OR masks).
- `pd.to_datetime()` mapping.
- `plt.subplots()` graphing logic.

## IV. RESULTS AND DISCUSSION
Analytical outputs highlight:
- Substantial spikes in user enrollment specifically around free courses, regardless of domain.
- The 'Beginner' level category sustains a generally higher volume metric than the 'Advanced' category, indicating the overall market demand leans toward foundational content.
- Bar charts demonstrate clear subscriber supremacy in generalized fields like Web Development and Data Science.

## V. CONCLUSION
Through structured data science approaches, we have successfully cleansed raw data and translated it into quantitative knowledge. This beginner-level project illuminates the core competencies of data analysis—parsing, filtering, sorting, and projecting—to achieve an understanding of broad, complex datasets.

## VI. FUTURE SCOPE
Following this exploratory framework, predictive modelling can be implemented. Machine learning mechanisms could accurately project course subscription outcomes based strictly on incoming metric variables.
