import json

data = {
    "name": "Jason Park",
    "major": "Industrial Engineering",
    "course": "CS 1301",
    "studyGoal": "Stay consistent with daily practice and improve coding logic",
    "favoriteTopic": "Functions",
    "averageFocusGoal": 8,
    "motivationLevel": 9
}

with open("data.json", "w") as f:
    json.dump(data, f, indent=4)

print("✅ data.json updated successfully!")


