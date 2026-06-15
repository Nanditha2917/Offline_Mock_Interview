import requests
from bs4 import BeautifulSoup
import sqlite3

urls = [

    "https://www.sanfoundry.com/1000-electronics-engineering-questions-answers/",

    "https://www.sanfoundry.com/1000-digital-electronics-questions-answers/",

    "https://www.sanfoundry.com/1000-microprocessor-questions-answers/",

    "https://www.sanfoundry.com/1000-embedded-system-questions-answers/"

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

        for tag in soup.find_all(["h1","h2","h3"]):

            text = tag.get_text().strip()

            if len(text) > 15:

                questions.append(text)

    except Exception as e:

        print("Error:", e)

questions = list(set(questions))

conn = sqlite3.connect("database.db")

cursor = conn.cursor()

cursor.execute("""

CREATE TABLE IF NOT EXISTS hardware_questions(

id INTEGER PRIMARY KEY AUTOINCREMENT,

question TEXT

)

""")

cursor.execute("DELETE FROM hardware_questions")

for q in questions[:100]:

    cursor.execute("""

    INSERT INTO hardware_questions(question)
    VALUES(?)

    """, (q,))

conn.commit()

conn.close()

print("Hardware Questions Added Successfully")
print("Total Hardware Questions :", len(questions))