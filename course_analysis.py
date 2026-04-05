import pandas as pd
import matplotlib.pyplot as plt
import seaborn as asns

# =====================================================================
# ONLINE COURSES DATA ANALYSIS PROJECT (Beginner Friendly)
# =====================================================================

print("--- 1. READING THE DATASET ---")
# 1. Reading the CSV file using Pandas
# 'courses.csv' is the file we are analyzing
df = pd.read_csv("courses.csv")
print("Original Dataset Preview:")
print(df.head())
print("\n")

print("--- 2. DATA CLEANING ---")
# Check how many rows and columns we have initially
print(f"Initial shape: {df.shape} (rows, columns)")

# a) Handling Duplicate values
# Finding out if any rows are exactly the same and removing them
df = df.drop_duplicates()
print(f"Shape after removing duplicates: {df.shape}")

# b) Handling Null (missing) values
# Dropping rows that have missing values (NaN/null) in any column
df = df.dropna()
print(f"Shape after removing missing values: {df.shape}\n")


print("--- 3. DATE-TIME OPERATIONS ---")
# The 'published_date' is just text right now. We convert it to a proper Date format.
df['published_date'] = pd.to_datetime(df['published_date'])

# Extracting just the year from the date and making a new column called 'year'
df['year'] = df['published_date'].dt.year
print(df[['course_name', 'published_date', 'year']].head())
print("\n")


print("--- 4. SELECTING COLUMNS ---")
# Selecting specific columns we want to focus on: course_name, subject, and price
selected_columns = df[['course_name', 'subject', 'price']]
print(selected_columns.head())
print("\n")


print("--- 5. FILTERING DATA ---")
# a) Free Courses (price is 0)
free_courses = df[df['price'] == 0]
print("Free Courses:")
print(free_courses[['course_name', 'price']])

# b) Paid Courses (price greater than 0)
paid_courses = df[df['price'] > 0]
print("\nPaid Courses Count:", len(paid_courses))

# c) Courses where price is less than 1000
budget_courses = df[df['price'] < 1000]

# d) Courses where the subject is 'Python'
python_courses = df[df['subject'] == 'Python']
print("\nPython Courses:")
print(python_courses[['course_name', 'subject']])
print("\n")


print("--- 6. CONDITIONAL FILTERING (AND / OR) ---")
# AND (&): Both conditions must be true
# Example: Subject is 'Python' AND course is Free
free_python = df[(df['subject'] == 'Python') & (df['price'] == 0)]
print("Free Python Courses:\n", free_python[['course_name', 'price']])

# OR (|): At least one condition must be true
# Example: Level is 'Advanced' OR price is exactly 0
adv_or_free = df[(df['level'] == 'Advanced') | (df['price'] == 0)]
print("\nAdvanced OR Free Courses Count:", len(adv_or_free))
print("\n")


print("--- 7. SORTING DATA ---")
# a) Sorting by price (Ascending - Lowest to Highest)
low_to_high = df.sort_values(by='price', ascending=True)
print("Cheapest courses first:\n", low_to_high[['course_name', 'price']].head(3))

# b) Sorting by subscribers (Descending - Highest to Lowest)
most_popular = df.sort_values(by='subscribers', ascending=False)
print("\nMost Popular courses first:\n", most_popular[['course_name', 'subscribers']].head(3))
print("\n")


print("--- 8. FINDING SPECIFIC VALUES ---")
# a) Maximum/Minimum price
max_price = df['price'].max()
min_price = df['price'].min()
print(f"Maximum Price: {max_price}, Minimum Price: {min_price}")

# b) Course with the Highest Subscribers
highest_subs_course = df[df['subscribers'] == df['subscribers'].max()]
print("\nCourse with Highest Subscribers:")
print(highest_subs_course[['course_name', 'subscribers']])

# c) Top 5 Courses overall (by subscribers)
top_5 = df.sort_values(by='subscribers', ascending=False).head()
print("\nTop 5 Courses by Subscribers:\n", top_5[['course_name', 'subscribers']])
print("\n")


print("--- 9. GROUPBY OPERATIONS ---")
# Grouping data to find aggregates

# a) How many subscribers does each subject have in total?
# Group by 'subject', select 'subscribers', and sum them up
subs_by_subject = df.groupby('subject')['subscribers'].sum().reset_index()
print("Total Subscribers per Subject:\n", subs_by_subject)

# b) What is the highest number of subscribers per course level?
max_subs_by_level = df.groupby('level')['subscribers'].max().reset_index()
print("\nMaximum Subscribers by Level:\n", max_subs_by_level)
print("\n")


print("--- 10. VISUALIZATION ---")
# Let's create some simple graphs to visualize our insights!

# Setting the style of our plots
# Note: In seaborn 'asns' alias was used above by typo but kept as standard 'sns' below would be better. Let's fix alias here.
import seaborn as sns
sns.set_theme(style="whitegrid")

# Create a figure with 2 subplots (1 row, 2 columns)
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Plot 1: Bar chart of Total Subscribers by Subject
sns.barplot(x='subject', y='subscribers', data=subs_by_subject, ax=axes[0], palette='viridis')
axes[0].set_title('Total Subscribers per Subject')
axes[0].set_ylabel('Total Subscribers')
axes[0].set_xlabel('Subject')

# Plot 2: Scatter plot of Price vs Subscribers
sns.scatterplot(x='price', y='subscribers', hue='level', data=df, ax=axes[1], s=100)
axes[1].set_title('Price vs Number of Subscribers')
axes[1].set_ylabel('Subscribers')
axes[1].set_xlabel('Price')

plt.tight_layout()
# Save the plot as an image instead of just showing it
plt.savefig("analysis_results.png")
print("Visualizations saved as 'analysis_results.png'.")
print("--- End of Script ---")
