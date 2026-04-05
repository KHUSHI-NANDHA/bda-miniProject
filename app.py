from flask import Flask, render_template
import pandas as pd
import matplotlib
# Use Agg backend for matplotlib to prevent threading issues in Flask
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import os

app = Flask(__name__)

@app.route('/')
def home():
    # 1. READ CSV
    df = pd.read_csv("courses.csv")
    
    # 2. DATA CLEANING
    df = df.drop_duplicates()
    df = df.dropna()
    
    # 3. STATS
    total_courses = len(df)
    free_courses = len(df[df['price'] == 0])
    paid_courses = len(df[df['price'] > 0])
    
    # 4. TABLES (Convert to HTML for easy rendering)
    # Top 5 courses by subscribers
    top_5 = df.sort_values(by='subscribers', ascending=False).head()[['course_name', 'subscribers', 'subject']]
    top_5_html = top_5.to_html(classes="table table-striped table-hover", index=False)
    
    # Total subscribers by subject
    subs_by_subject = df.groupby('subject')['subscribers'].sum().reset_index()
    subs_by_subject_html = subs_by_subject.to_html(classes="table table-striped", index=False)
    
    # Max Price and Min Price
    max_price = df['price'].max()
    min_price = df['price'].min()
    highest_subs = df['subscribers'].max()
    
    # 5. VISUALIZATION
    # Make sure static directory exists
    if not os.path.exists("static"):
        os.makedirs("static")
        
    sns.set_theme(style="whitegrid")
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    
    # Plot 1: Total Subscribers per Subject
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
    chart_path = os.path.join("static", "analysis_results.png")
    plt.savefig(chart_path)
    plt.close() # Close to free up memory

    # Render template with variables
    return render_template(
        "index.html", 
        total_courses=total_courses,
        free_courses=free_courses,
        paid_courses=paid_courses,
        max_price=max_price,
        min_price=min_price,
        highest_subs=highest_subs,
        top_5_html=top_5_html,
        subs_by_subject_html=subs_by_subject_html,
        chart_url=chart_path
    )

if __name__ == '__main__':
    app.run(debug=True, port=5000)
