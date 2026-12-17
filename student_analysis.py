import os
import requests
import pandas as pd
import matplotlib.pyplot as plt
# API endpoint
API_URL = "http://127.0.0.1:5000/students"
# Save chart in the current project folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CHART_PATH = os.path.join(BASE_DIR, "student_scores.png")
def analyze_student_scores():
    try:
        # Fetch student data from REST API
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        data = response.json()
        # Convert JSON data into DataFrame
        students = data["students"]
        df = pd.DataFrame(students)
        # Validate required columns
        if not {"name", "score"}.issubset(df.columns):
            raise ValueError("API response is missing name or score.")
        # Calculate average score
        df["score"] = pd.to_numeric(df["score"], errors="raise")
        average_score = df["score"].mean()
        print("\nSTUDENT TEST SCORE ANALYSIS")
        print("---------------------------")
        print(df.to_string(index=False))
        print("\nAverage Student Score:", round(average_score, 2))
        # Create bar chart
        plt.figure(figsize=(9, 5))
        plt.bar(df["name"], df["score"])
        plt.axhline(
            y=average_score,
            linestyle="--",
            label=f"Average: {average_score:.2f}"
        )
        plt.title("Student Test Scores")
        plt.xlabel("Student Names")
        plt.ylabel("Test Scores")
        plt.ylim(0, 100)
        plt.legend()
        plt.tight_layout()
        # Save and display chart
        plt.savefig(CHART_PATH)
        print("\nChart saved successfully:", CHART_PATH)
        plt.show()
    except requests.exceptions.RequestException as error:
        print("API connection error:", error)
    except (ValueError, KeyError) as error:
        print("Data processing error:", error)
if __name__ == "__main__":
    analyze_student_scores()
