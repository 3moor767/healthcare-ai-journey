import pandas as pd
import matplotlib.pyplot as plt

cohort_df = pd.DataFrame({
    "patient_id": [f"P{i:03d}" for i in range(1, 13)],
    "diagnosis": [
        "Normal", "Normal", "Normal", "Normal", "Normal", "Normal",
        "Pneumonia", "Pneumonia", "Pneumonia", "Pneumonia",
        "Tumor", "Tumor"
    ],
    "age": [29, 34, 41, 25, 38, 45, 52, 61, 48, 57, 68, 74],
    "modality": ["CXR"] * 12,
    "confidence_score": [0.95, 0.91, 0.88, 0.97, 0.90, 0.93, 0.89, 0.92, 0.86, 0.94, 0.96, 0.91]
})

def plot_cohort_summary(df: pd.DataFrame) -> None:
    fig, axes = plt.subplots(1, 2, figsize = (12, 4))

    count = df["diagnosis"].value_counts()
    axes[0].bar(count.index, count.values, color = ["green", "red", "blue"])
    axes[0].set_title("Diagnosis Distribution")
    axes[0].set_xlabel("Diagnosis")
    axes[0].set_ylabel("Patient Count")

    normal_age = df[df["diagnosis"] == "Normal" ]["age"]
    pneumonia_age = df[df["diagnosis"] == "Pneumonia"]["age"]
    tumor_age = df[df["diagnosis"] == "Tumor"]["age"]

    axes[1].boxplot([normal_age, pneumonia_age, tumor_age], tick_labels = ("Normal", "Pneumonia", "Tumor"))
    axes[1].set_title("Age per Diagnosis")
    axes[1].set_xlabel("Diagnosis Type")
    axes[1].set_ylabel("Age (Year)")

    plt.tight_layout()
    plt.savefig("week-03-matplotlib-visualization/cohort_fig.png")
    plt.show()


plot_cohort_summary(cohort_df)