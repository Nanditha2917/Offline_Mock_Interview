import requests
from bs4 import BeautifulSoup
import sqlite3

urls = [

    "https://www.geeksforgeeks.org/oops-interview-questions/",

    "https://www.geeksforgeeks.org/dbms-interview-questions/",

    "https://www.geeksforgeeks.org/computer-network-tutorials/",

    "https://www.geeksforgeeks.org/operating-systems/",

    "https://www.geeksforgeeks.org/dsa-interview-questions/"

]

headers = {
    "User-Agent":"Mozilla/5.0"
}

questions = []

for url in urls:

    try:

        response = requests.get(
            url,
            headers=headers
        )

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        tags = soup.find_all([
            "h1",
            "h2",
            "h3",
            "strong"
        ])

        for tag in tags:

            text = tag.get_text().strip()

            if (
                len(text) > 15
                and len(text) < 150
            ):

                questions.append(text)

    except Exception as e:

        print("Error:", e)

questions = list(set(questions))

conn = sqlite3.connect("database.db")

cursor = conn.cursor()

cursor.execute("""

CREATE TABLE IF NOT EXISTS theory_questions(

id INTEGER PRIMARY KEY AUTOINCREMENT,

question TEXT

)

""")

cursor.execute("DELETE FROM theory_questions")

for q in questions[:200]:

    cursor.execute("""

    INSERT INTO theory_questions(question)
    VALUES(?)

    """, (q,))

conn.commit()

conn.close()

print("Software Theory Questions Added")
print("Total Questions :", len(questions))