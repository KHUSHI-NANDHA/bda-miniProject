# Presentation outline: Big Data Analytics of Online Courses

---

## Slide 1: Title Slide
**Data Analysis of Online Courses using Python**
- Presenter Name: [Your Name]
- Course/Project: Big Data Analytics Mini-Project
- Tech Stack: Python, Pandas, Matplotlib

---

## Slide 2: Problem Statement 
- **The Context**: The online learning industry is growing massively. platforms like Udemy host millions of learners.
- **The Problem**: How do creators know what course topics are popular, and at what level? What is the impact of course price?
- **The Solution**: We analyze a dataset of online courses to discover these trends using Python!

---

## Slide 3: Objectives
- Read and thoroughly clean messy raw data.
- Analyze fields like Course Price, Subscribers, and Level.
- Perform advanced filtering (e.g. Find 'Free Python Courses').
- Visualize our findings cleanly.

---

## Slide 4: Dataset Overview 
Our `courses.csv` has the following columns:
- `course_name` (e.g. Python for Beginners)
- `subject` (e.g. Python, Web Dev)
- `price` (e.g. 0 for Free)
- `subscribers` (e.g. 15,000)
- `level` (e.g. Beginner, Advanced)
- `published_date` (e.g. 2022-01-15)

---

## Slide 5: The Python Workflow (Pandas)
**Data Cleaning:**
- Dropping duplicates using `df.drop_duplicates()`
- Dealing with missing values via `df.dropna()`

**Data Filtering & Sorting:**
- Free courses: `df[df['price'] == 0]`
- Sorting by top popularity: `df.sort_values('subscribers', ascending=False)`
- Aggregation: `df.groupby('subject')['subscribers'].sum()`

---

## Slide 6: Visualizations
*(Insert Bar Chart image here from `analysis_results.png`)*
- Visual 1 shows which subject has the most overall subscribers (Dominantly Web Dev & Data Science). 

*(Insert Scatter Plot image here from `analysis_results.png`)*
- Visual 2 charts Price VS Subscribers, color-sorted by level. We can clearly observe the correlation between lower price and high volume.

---

## Slide 7: Project Insights
1. **Free is King**: Free courses dramatically dominate the highest subscriber counts. It's a great marketing funnel.
2. **Beginner Needs**: "Beginner" or "All Levels" courses heavily outperform "Advanced" courses. The market is leaning toward general fundamentals.
3. **Top Subjects**: Python, Web Development, and general Data Science draw peak traffic.

---

## Slide 8: Conclusion & Future Scope
- **Conclusion**: Pandas makes it extremely easy to turn unstructured messy Excel data into sharp, actionable business decisions.
- **Future Scope**: We plan to implement machine learning algorithms to actually *predict* how many subscribers a course will get depending on its launch price!

---

## Slide 9: Q&A
**Thank You!**
- Any questions about Pandas, Data Cleaning, or our Results?
