# Data Analysis of Online Courses using Python

**A beginner-friendly Data Analytics project using Python and Pandas.**

## 1. Problem Statement
With the explosion of online learning, platforms host thousands of courses. Students and creators face the challenge of determining what makes a course popular, which subjects have the highest engagement, and how price impacts course subscriptions. 

## 2. Objective of the Project
This project explores a dataset of online courses (similar to Udemy) to uncover actionable insights. The main objectives include:
- Cleaning raw data to ensure accuracy.
- Using **Python** and **Pandas** to manipulate and inspect the dataset.
- Uncovering patterns such as what subject is most popular, the difference in engagement between beginner and advanced levels, and if free courses naturally get more subscribers.
- Visualizing these insights easily using Matplotlib and Seaborn.

## 3. Dataset Description
The dataset is `courses.csv`. It contains the following columns:
- `course_name`: Title of the course.
- `subject`: The main category the course falls into (e.g., Python, Web Dev, Data Science).
- `price`: Cost of the course (0 if it is a free course).
- `subscribers`: The total number of students enrolled.
- `level`: Difficulty level (Beginner, Intermediate, Advanced, All Levels).
- `published_date`: The date the course was launched.

## 4. Python Implementation Summary
See `course_analysis.py` for the step-by-step implementation.
The Python script demonstrates fundamental data analytic skills:
1. **Reading Data**: Bringing the dataset into a Pandas DataFrame.
2. **Data Cleaning**: Discarding duplicates and nulls.
3. **Column Selection**: Focusing only on relevant data columns.
4. **Data Filtering**: Checking for `price == 0` or courses specific to just 'Python'. Also applying compound conditions (AND/OR).
5. **Sorting**: Identifying the lowest priced courses and the ones with the highest subscriber count.
6. **Finding Extremes**: Identifying max/min prices and top 5 courses.
7. **GroupBy**: Aggregating data, for example, grouping by `subject` and finding the maximum or sum of subscribers in that category.
8. **Date-time Operations**: Breaking down `published_date` down to just the year for yearly analysis.
9. **Visualization**: Generating informative Bar Charts and Scatter Plots.

## 5. Visualizations
The script saves analysis results into `analysis_results.png`. It focuses on:
- **Total Subscribers per Subject (Bar Chart)**: Clearly showing which domain has the highest total number of learners.
- **Price vs Subscribers (Scatter Plot)**: Examining the correlation to see if higher-priced courses naturally have lower subscriber counts, heavily color-segmented by `level`.

## 6. Results and Insights
1. **Data Science & Web Dev** generally lead the numbers in total course subscribers.
2. Free courses (`price == 0`) acquire large numbers of subscribers very rapidly, showing a great way for creators to quickly build an audience.
3. Beginner-level courses attract the highest volume of students compared to advanced courses.

## 7. Conclusion
Using simple Python and Pandas commands, we transformed raw, unorganized CSV course data into valuable knowledge. Creating simple visuals allows us to understand instantly what type of content draws the largest audience.

## 8. Future Scope
- **Machine Learning Integration**: Predict course subscriber count based on the price and level.
- **Sentiment Analysis**: Analyze course reviews to see if free courses have higher or lower ratings.
- **Interactive Dashboards**: Put these findings into an interactive dashboard using Streamlit or Tableau.
