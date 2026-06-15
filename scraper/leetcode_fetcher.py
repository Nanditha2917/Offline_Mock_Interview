import requests
import sqlite3

url = "https://leetcode.com/api/problems/all/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

data = response.json()

questions = data['stat_status_pairs']

conn = sqlite3.connect("database.db")

cursor = conn.cursor()

cursor.execute("""

CREATE TABLE IF NOT EXISTS coding_questions(

id INTEGER PRIMARY KEY AUTOINCREMENT,
title TEXT,
difficulty TEXT

)

""")

cursor.execute("DELETE FROM coding_questions")

difficulty_map = {

    1: "Easy",
    2: "Medium",
    3: "Hard"

}

for q in questions[:50]:

    title = q['stat']['question__title']

    level = q['difficulty']['level']

    difficulty = difficulty_map.get(level, "Easy")

    cursor.execute("""

    INSERT INTO coding_questions(
    title,
    difficulty
    )

    VALUES(?,?)

    """,

    (
        title,
        difficulty
    ))

conn.commit()

conn.close()

print("LeetCode Questions Added Automatically")