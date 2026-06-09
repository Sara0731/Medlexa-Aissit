import json
import os

# 🔹 Get the correct folder path (where this file exists)
base_path = os.path.dirname(os.path.abspath(__file__))

# 🔹 Build full path to JSON file
file_path = os.path.join(base_path, "data", "medical_data.json")

# 🔹 DEBUG (you can remove later)
print("Looking for file at:", file_path)
print("Files in folder:", os.listdir(base_path))

# 🔹 Load JSON data safely
try:
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)
except FileNotFoundError:
    print("❌ ERROR: medical_data.json file not found!")
    data = []

# 🔹 Synonyms for better search
synonyms = {
    "sugar": "diabetes",
    "bp": "hypertension",
    "pressure": "hypertension",
    "temperature": "fever"
}

# 🔹 Preprocess query
def preprocess_query(query):
    query = query.lower()

    for key, value in synonyms.items():
        if key in query:
            query += " " + value

    return query


# 🔹 Search function
def search(query, k=3):
    if not data:
        return []

    query = preprocess_query(query)

    scored_results = []

    for item in data:
        score = 0

        # Match topic
        if item["topic"].lower() in query:
            score += 3

        # Match section
        if item["section"].lower() in query:
            score += 2

        # Match content words
        for word in query.split():
            if word in item["content"].lower():
                score += 1

        if score > 0:
            scored_results.append((score, item))

    # Sort results
    scored_results.sort(key=lambda x: x[0], reverse=True)

    # Return top k
    results = [item for score, item in scored_results[:k]]

    return results