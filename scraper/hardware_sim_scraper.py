import requests
from bs4 import BeautifulSoup
import sqlite3

url = "https://www.sanfoundry.com/embedded-system-questions-answers/"

headers = {
    "User-Agent":"Mozilla/5.0"
}

response = requests.get(
    url,
    headers=headers
)

soup = BeautifulSoup(
    response.text,
    "html.parser"
)

questions = []

for tag in soup.find_all(["h1","h2","h3"]):

    text = tag.get_text().strip()

    if len(text) > 15:

        questions.append(text)

questions = list(set(questions))

conn = sqlite3.connect("database.db")

cursor = conn.cursor()

cursor.execute("""

CREATE TABLE IF NOT EXISTS hardware_sim_questions(

id INTEGER PRIMARY KEY AUTOINCREMENT,

question TEXT,
difficulty TEXT

)

""")

cursor.execute("DELETE FROM hardware_sim_questions")

for q in questions[:100]:

    difficulty = "Easy"

    if len(q) > 50:
        difficulty = "Medium"

    cursor.execute("""

    INSERT INTO hardware_sim_questions(

    question,
    difficulty

    )

    VALUES(?,?)

    """,

    (
        q,
        difficulty
    ))

conn.commit()

conn.close()

print("Hardware Simulation Questions Added")
print("Total Questions :", len(questions))