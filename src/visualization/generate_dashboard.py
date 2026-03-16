import os
from jinja2 import Environment, FileSystemLoader

def generate_dashboard(output_path):
    """
    Generates an HTML dashboard using Jinja2 templates and saves it to the specified output path.
    """
    # Paths to the generated charts and JSON outputs
    paths = {
        "content_pie": r"D:\PRASAD\Project for money\speech-processing-project\output\charts\content_classification_pie.png",
        "content_bar": r"D:\PRASAD\Project for money\speech-processing-project\output\charts\content_classification_bar.png",
        "age_histogram": r"D:\PRASAD\Project for money\speech-processing-project\output\charts\age_estimations_histogram.png",
        "age_boxplot": r"D:\PRASAD\Project for money\speech-processing-project\output\charts\age_distribution_boxplot.png",
        "age_trends": r"D:\PRASAD\Project for money\speech-processing-project\output\charts\age_estimation_trends.png",
        "song_stacked": r"D:\PRASAD\Project for money\speech-processing-project\output\charts\song_preferences_by_genre_era.png",
        "song_pie_genre": r"D:\PRASAD\Project for money\speech-processing-project\output\charts\genre_distribution_pie_chart.png",
        "song_pie_era": r"D:\PRASAD\Project for money\speech-processing-project\output\charts\era_distribution_pie_chart.png",
        "song_heatmap": r"D:\PRASAD\Project for money\speech-processing-project\output\charts\song_preferences_heatmap.png",
        "song_age_group": r"D:\PRASAD\Project for money\speech-processing-project\output\charts\age_group_distribution.png",
        # JSON Outputs
        "inappropriate_talk_results": r"D:\PRASAD\Project for money\speech-processing-project\data\flagged_content\inappropriate_talk_results.json",
        "age_results": r"D:\PRASAD\Project for money\speech-processing-project\data\age_estimation\age_results.json",
        "song_preferences": r"D:\PRASAD\Project for money\speech-processing-project\data\song_analysis\song_preferences.json",
    }

    # Updated template content with grid layout
    template_content = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Analysis Dashboard</title>
    <style>
        body, h1, h2, p, ul, li {
            margin: 0;
            padding: 0;
        }
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(to right, #f0f4f8, #d3e0e9);
            color: #333;
            line-height: 1.6;
            padding: 20px;
        }
        h1 {
            font-size: 2em;
            text-align: center;
            margin-bottom: 20px;
            color: #4a90e2;
        }
        h2 {
            font-size: 1.6em;
            margin-bottom: 10px;
            color: #4a90e2;
        }
        .section {
            margin-bottom: 30px;
        }
        .grid {
            display: grid;
            gap: 20px;
        }
        .rectangular-grid {
            grid-template-columns: repeat(3, 1fr);
            row-gap: 30px; /* Adds space between rows */
        }
        .square-grid {
            grid-template-columns: repeat(2, 1fr);
            row-gap: 30px; /* Adds space between rows */
        }
        img {
            width: 100%;
            height: auto;
            border-radius: 8px;
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }
        img:hover {
            transform: scale(1.05);
            box-shadow: 0 6px 12px rgba(0, 0, 0, 0.3);
        }
        ul {
            list-style-type: none;
            margin: 20px 0;
            padding: 0;
        }
        li {
            margin: 10px 0;
        }
        a {
            text-decoration: none;
            color: white;
            font-weight: bold;
            display: block;
            padding: 10px 15px;
            border-radius: 5px;
            text-align: center;
            background: linear-gradient(90deg, #4a90e2, #1e70bf);
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }
        a:hover {
            transform: scale(1.05);
            box-shadow: 0 6px 12px rgba(0, 0, 0, 0.3);
        }
        @media screen and (max-width: 768px) {
            .rectangular-grid, .square-grid {
                grid-template-columns: 1fr; /* Stack images on smaller screens */
            }
        }
    </style>
</head>
<body>
    <h1>Analysis Dashboard</h1>

    <div class="section">
        <h2>Content Classification</h2>
        <div class="grid rectangular-grid">
            <img src="{{ paths['content_pie'] }}" alt="Content Classification Pie Chart">
            <img src="{{ paths['content_bar'] }}" alt="Content Classification Bar Chart">
        </div>
    </div>

    <div class="section">
        <h2>Age Estimation</h2>
        <div class="grid rectangular-grid">
            <img src="{{ paths['age_histogram'] }}" alt="Age Histogram">
            <img src="{{ paths['age_boxplot'] }}" alt="Age Boxplot">
            <img src="{{ paths['age_trends'] }}" alt="Age Estimation Trends">
        </div>
    </div>

    <div class="section song-preferences">
        <h2>Song Preferences</h2>
        <!-- Row 1: Rectangular Images (3 per Row) -->
        <div class="grid rectangular-grid">
            <img src="{{ paths['song_stacked'] }}" alt="Song Preferences by Genre and Era">
            <img src="{{ paths['song_pie_genre'] }}" alt="Genre Distribution Pie Chart">
            <img src="{{ paths['song_pie_era'] }}" alt="Era Distribution Pie Chart">
        </div>
        <!-- Add spacing between rows -->
        <div style="margin: 40px 0;"></div>
        <!-- Row 2: Square Images (2 per Row) -->
        <div class="grid square-grid">
            <img src="{{ paths['song_heatmap'] }}" alt="Song Preferences Heatmap">
            <img src="{{ paths['song_age_group'] }}" alt="Age Group Distribution">
        </div>
    </div>

    <div class="section json-results">
        <h2>Results JSON</h2>
        <ul>
            <li><a href="{{ paths['inappropriate_talk_results'] }}">Inappropriate Talk Results</a></li>
            <li><a href="{{ paths['age_results'] }}">Age Results</a></li>
            <li><a href="{{ paths['song_preferences'] }}">Song Preferences</a></li>
        </ul>
    </div>
</body>
</html>

"""




    # Use Jinja2 to render the template
    env = Environment(loader=FileSystemLoader(os.getcwd()))
    template = env.from_string(template_content)

    # Render the HTML
    rendered_html = template.render(paths=paths)

    # Print a preview of the rendered HTML
    print("Rendered HTML preview (first 500 characters):\n", rendered_html[:500])

    # Save to output file
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(rendered_html)
        print(f"Dashboard generated at {output_path}")
    except Exception as e:
        print(f"Error while writing HTML to file: {e}")


if __name__ == "__main__":
    output_dashboard_path = "output/dashboard.html"
    generate_dashboard(output_dashboard_path)
