import os
import pandas as pd
import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer

# Set up the LLM and tokenizer
llm_model = AutoModelForSequenceClassification.from_pretrained("t5-base")
tokenizer = AutoTokenizer.from_pretrained("t5-base")

# Set up the folder structure
folder_path = "assignment_3"

# Define the function to classify reports
def classify_report(report):
    # Preprocess the report
    inputs = tokenizer(report, return_tensors="pt")

    # Use the LLM to classify the report
    outputs = llm_model(**inputs)
    logits = outputs.logits
    _, predicted_class = torch.max(logits, dim=1)

    # Map the predicted class to a label
    if predicted_class == 0:
        label = "bug"
    elif predicted_class == 1:
        label = "question"
    else:
        label = "petition"

    return label

# Define the function to create the CSV summary
def create_csv_summary(reports):
    # Create a pandas DataFrame from the reports
    df = pd.DataFrame(reports, columns=["report"])

    # Classify each report
    df["label"] = df["report"].apply(classify_report)

    # Save the CSV summary
    df.to_csv(os.path.join(folder_path, "summary.csv"), index=False)

# Define the function to run the project
def run_project():
    # Get the list of reports
    reports = os.listdir(folder_path)

    # Create the CSV summary
    create_csv_summary(reports)

    # Run the project
    print("Project running...")

# Run the project
if __name__ == "__main__":
    run_project()