import plotly.express as px
import pandas as pd
import csv


def plot_marks_and_mean(file_path):
    with open(file_path, newline="") as f:
        reader = csv.reader(f)
        file_data = list(reader)

    # Remove header
    file_data.pop(0)

    total_marks = 0
    total_entries = len(file_data)

    for marks in file_data:
        total_marks += float(marks[1])

    mean = total_marks / total_entries
    print(f"Mean for {file_path} is = {mean}")

    # Load with pandas
    df = pd.read_csv(file_path)

    fig = px.scatter(df, x="Student Number", y="Marks", title=f"Student Marks - {file_path}")

    fig.update_layout(
        shapes=[
            dict(
                type="line",
                x0=min(df["Student Number"]),
                x1=max(df["Student Number"]),
                y0=mean,
                y1=mean,
                line=dict(color="Red", dash="dash"),
                xref="x",
                yref="y"
            )
        ]
    )
    fig.update_yaxes(rangemode="tozero")

    # Only display once
    fig.show()


# Call the function once for each dataset (this shows only once per call)
plot_marks_and_mean("data1.csv")
plot_marks_and_mean("data2.csv")
