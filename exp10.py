import pandas as pd

data = {
    "Prompt_ID": ["P101", "P102", "P103", "P104", "P105"],
    "Task": [
        "Explain photosynthesis",
        "Write a formal email",
        "Python debugging",
        "Summarize a report",
        "Compare algorithms"
    ],
    "Weak_Prompt": [
        "Explain photosynthesis",
        "Write an email",
        "Fix my code",
        "Summarize this",
        "Compare them"
    ],
    "Improved_Prompt": [
        "Act as a science teacher. Explain photosynthesis to a student in college in five bullet points with an example.",
        "You are an email writing assistant. Draft a formal email to a college manager in under 100 words with a subject.",
        "Act as a Python tutor. Review this project code and explain the error in three bullet points with an example.",
        "You are a report analyst. Summarize this project report in five bullet points for a student.",
        "Act as a computer science teacher. Compare these algorithms in a table with examples."
    ]
}

df = pd.DataFrame(data)

def evaluate_prompt(prompt):
    text = prompt.lower()

    features = {
        "Role": any(word in text for word in ["act as", "you are"]),
        "Context": any(word in text for word in [
            "student", "manager", "college", "project", "report"
        ]),
        "Clear task": any(word in text for word in [
            "explain", "draft", "review", "summarize", "compare"
        ]),
        "Constraints": any(word in text for word in [
            "words", "bullet", "under", "three", "five"
        ]),
        "Output format": any(word in text for word in [
            "table", "subject", "bullet points", "example"
        ])
    }

    return sum(features.values()), features

print("----- PROMPT DESIGN AND EVALUATION -----")

for _, row in df.iterrows():

    weak_score, _ = evaluate_prompt(row["Weak_Prompt"])

    improved_score, features = evaluate_prompt(
        row["Improved_Prompt"]
    )

    print("\nPrompt ID:", row["Prompt_ID"])
    print("Task:", row["Task"])

    print("Weak prompt score:", weak_score, "/5")

    print("Improved prompt score:", improved_score, "/5")

    print("Satisfied features:",
          ", ".join(k for k, v in features.items() if v))

    print("Evaluation:",
          "Improved" if improved_score > weak_score else "Needs review")

df["Weak_Score"] = df["Weak_Prompt"].apply(
    lambda x: evaluate_prompt(x)[0]
)

df["Improved_Score"] = df["Improved_Prompt"].apply(
    lambda x: evaluate_prompt(x)[0]
)

print("\n----- OVERALL SUMMARY -----")

print("Average weak prompt score:",
      round(df["Weak_Score"].mean(), 2))

print("Average improved prompt score:",
      round(df["Improved_Score"].mean(), 2))

print("\nEvaluation completed.")