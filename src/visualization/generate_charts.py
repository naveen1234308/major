import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import json
import numpy as np
from collections import Counter
from sklearn.metrics import roc_curve, auc, confusion_matrix

# 1. Content Classification (Offensive/Non-Offensive)
def plot_content_classification():
    classification_file = 'data/flagged_content/inappropriate_talk_results.json'
    with open(classification_file, 'r') as f:
        classification_data = json.load(f)
    
    labels = [entry['model_output']['label'] for entry in classification_data]
    label_counts = Counter(labels)

    # Pie Chart
    plt.figure(figsize=(6, 6))
    plt.pie(label_counts.values(), labels=label_counts.keys(), autopct='%1.1f%%', startangle=140, colors=['lightblue', 'salmon'])
    plt.title("Content Classification (Offensive vs Non-Offensive)")
    plt.savefig('output/charts/content_classification_pie.png')
    plt.close()

    # Bar Chart
    plt.figure(figsize=(8, 5))
    plt.bar(label_counts.keys(), label_counts.values(), color=['lightblue', 'salmon'])
    plt.title("Content Classification Frequency")
    plt.ylabel("Count")
    plt.savefig('output/charts/content_classification_bar.png')
    plt.close()

# 2. Age Estimation Results
def plot_age_estimation():
    import json
    import matplotlib.pyplot as plt

    # Path to the age estimation results file
    age_file = 'data/age_estimation/age_results.json'
    
    # Load the JSON file
    with open(age_file, 'r') as f:
        age_data = json.load(f)
    
    # Extract ages using the correct key
    ages = [entry['predicted_age'] for entry in age_data]
    
    # Plot the histogram
    plt.figure(figsize=(10, 6))
    plt.hist(ages, bins=10, color='skyblue', edgecolor='black')
    plt.title('Age Estimations Histogram', fontsize=16)
    plt.xlabel('Predicted Age', fontsize=14)
    plt.ylabel('Frequency', fontsize=14)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    
    # Save the plot
    output_path = 'output/charts/age_estimations_histogram.png'
    plt.savefig(output_path)
    plt.close()

    print(f"Age estimations histogram saved at {output_path}")

    # Box Plot
    plt.figure(figsize=(6, 4))
    plt.boxplot(ages, vert=False)
    plt.title("Age Distribution Box Plot")
    plt.xlabel("Age")
    plt.savefig('output/charts/age_distribution_boxplot.png')
    plt.close()

    # Line Chart
    plt.figure(figsize=(8, 5))
    plt.plot(range(len(ages)), ages, marker='o', color='blue')
    plt.title("Age Estimation Trends")
    plt.xlabel("Chunk Index")
    plt.ylabel("Predicted Age")
    plt.savefig('output/charts/age_estimation_trends.png')
    plt.close()

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns  # For heatmaps


def plot_song_preferences():
    # Assuming the song preferences data is saved in 'song_preferences.json'
    song_preferences_file = "data/song_analysis/song_preferences.json"
    
    # Load the song preferences data
    try:
        df = pd.read_json(song_preferences_file)
    except Exception as e:
        print(f"Error loading song preferences data: {e}")
        return

    # Debugging outputs
    print("Data Preview:")
    print(df.head())
    print("\nColumns available in the data:")
    print(df.columns)

    # Check for the presence of required columns
    if ('type' in df.columns or 'genre' in df.columns) and 'era' in df.columns:
        # Use 'type' if available, otherwise fall back to 'genre'
        grouping_column = 'type' if 'type' in df.columns else 'genre'
        
        # Group by the relevant column and 'era'
        type_counts = df.groupby([grouping_column, 'era']).size().unstack(fill_value=0)

        # Bar plot of song preferences by genre/type and era
        type_counts.plot(kind='bar', stacked=True, figsize=(10, 6))
        plt.title("Song Preferences by Genre/Type and Era")
        plt.xlabel("Genre/Type")
        plt.ylabel("Count")
        plt.tight_layout()
        plt.savefig("output/charts/song_preferences_by_genre_era.png")
        plt.show()

        # Additional Visualizations
        # 1. Genre/Type Distribution Pie Chart
        genre_counts = df[grouping_column].value_counts()
        genre_counts.plot(kind='pie', autopct='%1.1f%%', figsize=(8, 8),
                          colors=['skyblue', 'lightgreen', 'lightcoral', 'gold', 'lightpink'])
        plt.title(f"{grouping_column.capitalize()} Distribution")
        plt.ylabel("")  # Remove the ylabel for better aesthetics
        plt.tight_layout()
        plt.savefig("output/charts/genre_distribution_pie_chart.png")
        plt.show()

        # 2. Era Distribution Pie Chart
        era_counts = df['era'].value_counts()
        era_counts.plot(kind='pie', autopct='%1.1f%%', figsize=(8, 8),
                        colors=['lightblue', 'lightyellow', 'lightgray', 'lightgreen'])
        plt.title("Era Distribution")
        plt.ylabel("")  # Remove the ylabel
        plt.tight_layout()
        plt.savefig("output/charts/era_distribution_pie_chart.png")
        plt.show()

        # 3. Age Group Histogram (if 'age_group' exists)
        if 'age_group' in df.columns:
            df['age_group'].value_counts().plot(kind='bar', color='salmon', figsize=(10, 6))
            plt.title("Age Group Distribution")
            plt.xlabel("Age Group")
            plt.ylabel("Count")
            plt.tight_layout()
            plt.savefig("output/charts/age_group_distribution.png")
            plt.show()

        # 4. Heatmap of Song Preferences by Genre/Type and Era
        # Use seaborn to generate a heatmap for the type_counts data (genre/type x era)
        plt.figure(figsize=(10, 6))
        sns.heatmap(type_counts, annot=True, cmap="YlGnBu", fmt="d", cbar=True)
        plt.title("Heatmap of Song Preferences by Genre/Type and Era")
        plt.xlabel("Era")
        plt.ylabel("Genre/Type")
        plt.tight_layout()
        plt.savefig("output/charts/song_preferences_heatmap.png")
        plt.show()

    else:
        print("Columns 'type' or 'genre' and 'era' are missing in the data. Please check the data generation process.")


# 4. ROC Curve and Confusion Matrix
def plot_model_evaluation():
    # Dummy data for demonstration
    y_true = [1, 0, 1, 1, 0, 0, 1, 0]  # True labels
    y_scores = [0.9, 0.1, 0.8, 0.7, 0.4, 0.3, 0.85, 0.2]  # Model scores

    # ROC Curve
    fpr, tpr, _ = roc_curve(y_true, y_scores)
    roc_auc = auc(fpr, tpr)

    plt.figure(figsize=(8, 6))
    plt.plot(fpr, tpr, color='darkorange', lw=2, label=f'ROC Curve (AUC = {roc_auc:.2f})')
    plt.plot([0, 1], [0, 1], color='gray', linestyle='--')
    plt.title("ROC Curve")
    plt.xlabel("False Positive Rate")
    plt.ylabel("True Positive Rate")
    plt.legend(loc="lower right")
    plt.savefig('output/charts/roc_curve.png')
    plt.close()

    # Confusion Matrix
    cm = confusion_matrix(y_true, [1 if s > 0.5 else 0 for s in y_scores])
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=['Non-Offensive', 'Offensive'], yticklabels=['Non-Offensive', 'Offensive'])
    plt.title("Confusion Matrix")
    plt.xlabel("Predicted Label")
    plt.ylabel("True Label")
    plt.savefig('output/charts/confusion_matrix.png')
    plt.close()

# 5. Processing Summary
def plot_processing_summary():
    # Dummy data for demonstration
    files = ['file16', 'file24', 'file25']
    chunks_per_file = [2, 2, 3]
    processing_times = [0.5, 0.7, 0.6, 0.8, 1.0, 0.9, 1.2]  # Dummy processing times

    # Bar Chart
    plt.figure(figsize=(8, 5))
    plt.bar(files, chunks_per_file, color='skyblue')
    plt.title("Chunks Processed Per File")
    plt.ylabel("Number of Chunks")
    plt.savefig('output/charts/chunks_per_file_bar.png')
    plt.close()

    # Scatter Plot
    plt.figure(figsize=(8, 5))
    plt.scatter(range(len(processing_times)), processing_times, color='green', marker='o')
    plt.title("Processing Time Per Chunk")
    plt.xlabel("Chunk Index")
    plt.ylabel("Time (s)")
    plt.savefig('output/charts/processing_time_scatter.png')
    plt.close()

# Run all functions
if __name__ == "__main__":
    plot_content_classification()
    plot_age_estimation()
    plot_song_preferences()
    plot_model_evaluation()
    plot_processing_summary()
