import os
import pandas as pd
import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer

# Set up the LLM and tokenizer
llm_model = AutoModelForSequenceClassification.from_pretrained('t5-base')
tokenizer = AutoTokenizer.from_pretrained('t5-base')

# Set up the folder structure
folder_path = 'assignment_3'
os.makedirs(folder_path, exist_ok=True)

# Define the function to classify reports
def classify_report(report):
    # Preprocess the report
    inputs = tokenizer(report, return_tensors='pt')
    
    # Use the LLM to classify the report
    outputs = llm_model(**inputs)
    logits = outputs.logits
    _, predicted_class = torch.max(logits, dim=1)
    
    # Map the predicted class to a label
    if predicted_class == 0:
        label = 'bug'
    elif predicted_class == 1:
        label = 'question'
    else:
        label = 'petition'
    
    return label

# Define the function to create the CSV summary
def create_csv_summary(reports):
    # Create a pandas DataFrame from the reports
    df = pd.DataFrame(reports, columns=['report'])
    
    # Classify each report
    df['label'] = df['report'].apply(classify_report)
    
    # Save the CSV summary
    df.to_csv(os.path.join(folder_path, 'summary.csv'), index=False)

# Define the function to create the Python project
def create_project():
    # Create a new Python project
    os.makedirs(os.path.join(folder_path, 'project'), exist_ok=True)
    
    # Create a new file for the main script
    with open(os.path.join(folder_path, 'project', 'main.py'), 'w') as f:
        f.write('import os\nimport pandas as pd\nimport torch\nfrom transformers import AutoModelForSequenceClassification, AutoTokenizer\n\n# Set up the LLM and tokenizer\nllm_model = AutoModelForSequenceClassification.from_pretrained("t5-base")\ntokenizer = AutoTokenizer.from_pretrained("t5-base")\n\n# Set up the folder structure\nfolder_path = "assignment_3"\n\n# Define the function to classify reports\ndef classify_report(report):\n    # Preprocess the report\n    inputs = tokenizer(report, return_tensors="pt")\n\n    # Use the LLM to classify the report\n    outputs = llm_model(**inputs)\n    logits = outputs.logits\n    _, predicted_class = torch.max(logits, dim=1)\n\n    # Map the predicted class to a label\n    if predicted_class == 0:\n        label = "bug"\n    elif predicted_class == 1:\n        label = "question"\n    else:\n        label = "petition"\n\n    return label\n\n# Define the function to create the CSV summary\ndef create_csv_summary(reports):\n    # Create a pandas DataFrame from the reports\n    df = pd.DataFrame(reports, columns=["report"])\n\n    # Classify each report\n    df["label"] = df["report"].apply(classify_report)\n\n    # Save the CSV summary\n    df.to_csv(os.path.join(folder_path, "summary.csv"), index=False)\n\n# Define the function to run the project\ndef run_project():\n    # Get the list of reports\n    reports = os.listdir(folder_path)\n\n    # Create the CSV summary\n    create_csv_summary(reports)\n\n    # Run the project\n    print("Project running...")')

    # Create a new file for the script to run the project
    with open(os.path.join(folder_path, 'project', 'run_project.py'), 'w') as f:
        f.write('import os\nimport pandas as pd\nimport torch\nfrom transformers import AutoModelForSequenceClassification, AutoTokenizer\n\n# Set up the LLM and tokenizer\nllm_model = AutoModelForSequenceClassification.from_pretrained("t5-base")\ntokenizer = AutoTokenizer.from_pretrained("t5-base")\n\n# Set up the folder structure\nfolder_path = "assignment_3"\n\n# Define the function to classify reports\ndef classify_report(report):\n    # Preprocess the report\n    inputs = tokenizer(report, return_tensors="pt")\n\n    # Use the LLM to classify the report\n    outputs = llm_model(**inputs)\n    logits = outputs.logits\n    _, predicted_class = torch.max(logits, dim=1)\n\n    # Map the predicted class to a label\n    if predicted_class == 0:\n        label = "bug"\n    elif predicted_class == 1:\n        label = "question"\n    else:\n        label = "petition"\n\n    return label\n\n# Define the function to create the CSV summary\ndef create_csv_summary(reports):\n    # Create a pandas DataFrame from the reports\n    df = pd.DataFrame(reports, columns=["report"])\n\n    # Classify each report\n    df["label"] = df["report"].apply(classify_report)\n\n    # Save the CSV summary\n    df.to_csv(os.path.join(folder_path, "summary.csv"), index=False)\n\n# Define the function to run the project\ndef run_project():\n    # Get the list of reports\n    reports = os.listdir(folder_path)\n\n    # Create the CSV summary\n    create_csv_summary(reports)\n\n    # Run the project\n    print("Project running...")\n\n# Run the project\nif __name__ == "__main__":\n    run_project()')

# Create the Python project
create_project()

# Run the project
os.system('python project/run_project.py')