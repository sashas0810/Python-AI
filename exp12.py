import pandas as pd
from pathlib import Path

data = {
    "Task_ID": ["G101", "G102", "G103", "G104", "G105"],
    "Topic": [
        "CSV Data Analysis",
        "Temperature Conversion",
        "Password Validation",
        "List Statistics",
        "Text Analysis"
    ],
    "Audience": [
        "Beginner Python student",
        "Beginner Python student",
        "Intermediate Python student",
        "Beginner Python student",
        "Beginner Python student"
    ],
    "Task_Description": [
        "Calculate average of numeric values in a CSV column",
        "Convert Celsius to Fahrenheit",
        "Generate a password checker",
        "Find minimum, maximum and range",
        "Count total and unique words"
    ],
    "Requirements": [
        "Validate column and ignore missing values",
        "Use F = (C * 9/5) + 32",
        "Check length, uppercase, lowercase, digit and special character",
        "Reject an empty list",
        "Normalize case and remove punctuation"
    ]
}

df = pd.DataFrame(data)

templates = {
    "CSV Data Analysis":
        'import pandas as pd\n'
        'def column_average(filename, column):\n'
        '    data = pd.read_csv(filename)\n'
        '    if column not in data.columns:\n'
        '        raise ValueError("Column not found")\n'
        '    values = pd.to_numeric(data[column], errors="coerce").dropna()\n'
        '    if values.empty:\n'
        '        raise ValueError("No numeric values available")\n'
        '    return round(values.mean(), 2)\n',

    "Temperature Conversion":
        'def celsius_to_fahrenheit(celsius):\n'
        '    if not isinstance(celsius, (int, float)):\n'
        '        raise TypeError("Temperature must be numeric")\n'
        '    return round((celsius * 9 / 5) + 32, 2)\n',

    "Password Validation":
        'def check_password(password):\n'
        '    checks = {\n'
        '        "Minimum 8 characters": len(password) >= 8,\n'
        '        "Uppercase": any(c.isupper() for c in password),\n'
        '        "Lowercase": any(c.islower() for c in password),\n'
        '        "Digit": any(c.isdigit() for c in password),\n'
        '        "Special character": any(not c.isalnum() for c in password)\n'
        '    }\n'
        '    for rule, passed in checks.items():\n'
        '        print(rule, ":", "Pass" if passed else "Fail")\n'
        '    return all(checks.values())\n',

    "List Statistics":
        'def list_statistics(values):\n'
        '    if not values:\n'
        '        raise ValueError("List cannot be empty")\n'
        '    return {"minimum": min(values), "maximum": max(values),\n'
        '            "range": max(values) - min(values)}\n',

    "Text Analysis":
        'import string\n'
        'def analyze_text(text):\n'
        '    cleaned = text.translate(str.maketrans("", "", string.punctuation)).lower()\n'
        '    words = cleaned.split()\n'
        '    return {"total_words": len(words), "unique_words": len(set(words))}\n'
}

output_dir = Path("generated_technical_content")
output_dir.mkdir(exist_ok=True)

print("----- TECHNICAL CONTENT AND PYTHON PROGRAM GENERATION -----")

for _, row in df.iterrows():

    topic = row["Topic"]
    code = templates[topic]

    explanation = (
        f"Topic: {topic}\n"
        f"Audience: {row['Audience']}\n"
        f"Task: {row['Task_Description']}\n"
        f"Requirements: {row['Requirements']}\n"
        "Approach: validate inputs, process data and present a clear result."
    )

    file_stem = row["Task_ID"].lower()

    (output_dir / f"{file_stem}.py").write_text(
        code, encoding="utf-8"
    )

    (output_dir / f"{file_stem}_notes.txt").write_text(
        explanation, encoding="utf-8"
    )

    print("\nTask ID:", row["Task_ID"])
    print(explanation)

    print("Saved:", file_stem + ".py",
          "and", file_stem + "_notes.txt")

print("\nTotal generated files:",
      len(list(output_dir.iterdir())))

print("Template-based generation completed. No external LLM is called.")