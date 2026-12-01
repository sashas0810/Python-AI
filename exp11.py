import pandas as pd

data = {
    "Example_ID": ["T101", "T102", "T103", "T104", "T105"],
    "Role": [
        "Sentiment analyst",
        "Customer feedback analyst",
        "Product review analyst",
        "Academic writing tutor",
        "Support analyst"
    ],
    "Task": [
        "Classify review sentiment",
        "Classify review sentiment",
        "Classify review sentiment",
        "Rewrite the sentence professionally",
        "Classify ticket priority"
    ],
    "Technique": [
        "Zero-Shot",
        "One-Shot",
        "Few-Shot",
        "Role-Based",
        "Few-Shot"
    ],
    "Input_Text": [
        "The delivery was quick and the product works perfectly.",
        "The battery stopped working after one day.",
        "The camera quality is poor and the screen is dull.",
        "hey, send me the project file now",
        "The application is unavailable for every user."
    ],
    "Example_Input": [
        "",
        "The service was excellent and helpful.",
        "",
        "",
        ""
    ],
    "Example_Output": ["", "Positive", "", "", ""]
}

df = pd.DataFrame(data)

positive_words = {
    "quick", "perfectly", "excellent", "helpful",
    "love", "early", "great"
}

negative_words = {
    "poor", "dull", "stopped", "broken",
    "slow", "unavailable"
}

def sentiment_demo(sentence):
    words = set(
        sentence.lower().replace(".", "").replace(",", "").split()
    )

    score = len(words & positive_words) - len(words & negative_words)

    if score > 0:
        return "Positive"
    elif score < 0:
        return "Negative"
    else:
        return "Neutral"

def construct_prompt(row):

    role = row["Role"]
    task = row["Task"]
    text = row["Input_Text"]
    technique = row["Technique"]

    if technique == "Zero-Shot":
        return f"You are a {role}. {task}: {text}"

    if technique == "One-Shot":
        return (
            f"You are a {role}. {task}. Example: "
            f"{row['Example_Input']} -> {row['Example_Output']}. "
            f"New input: {text}"
        )

    if technique == "Few-Shot":
        return (
            f"You are a {role}. {task}. Examples: "
            "Excellent service -> Positive; "
            "Poor quality -> Negative. "
            f"New input: {text}"
        )

    return f"Act as a {role}. {task}: {text}"

print("----- ROLE-BASED AND EXAMPLE-BASED PROMPTING -----")

for _, row in df.iterrows():

    prompt = construct_prompt(row)

    if "sentiment" in row["Task"].lower():
        response = sentiment_demo(row["Input_Text"])

    elif "priority" in row["Task"].lower():
        response = (
            "High" if "unavailable" in row["Input_Text"].lower()
            else "Low"
        )

    else:
        response = (
            "Suggested rewrite: Please share the project file "
            "at your earliest convenience."
        )

    print("\nID:", row["Example_ID"])
    print("Technique:", row["Technique"])
    print("Constructed prompt:", prompt)
    print("Python demonstration response:", response)

print("\nDemonstration completed.")
print("Responses use predefined Python rules, not a live LLM.")