import random
import requests
from bs4 import BeautifulSoup
import socket


# =========================================================
# INTERNET CHECK
# =========================================================

def internet_available():

    try:

        socket.create_connection(
            ("8.8.8.8", 53),
            timeout=3
        )

        return True

    except:

        return False


# =========================================================
# OFFLINE HR QUESTIONS
# =========================================================

offline_hr_questions = [

    "Tell me about yourself.",

    "Why should we hire you?",

    "What are your strengths?",

    "What are your weaknesses?",

    "Where do you see yourself in 5 years?",

    "Describe your final year project.",

    "Why do you want to join our company?",

    "How do you handle pressure?",

    "Tell me about a challenge you faced.",

    "Describe yourself in one minute."
]


# =========================================================
# FETCH HR QUESTION
# =========================================================

def fetch_hr_question():

    try:

        # =====================================
        # ONLINE MODE
        # =====================================

        if internet_available():

            print("ONLINE HR MODE")

            hr_urls = [

                "https://www.geeksforgeeks.org/hr-interview-questions-and-answers/",

                "https://www.geeksforgeeks.org/top-50-hr-interview-questions-and-answers/",

                "https://www.geeksforgeeks.org/common-job-interview-questions/"
            ]

            selected_url = random.choice(
                hr_urls
            )

            headers = {
                "User-Agent":
                "Mozilla/5.0"
            }

            response = requests.get(

                selected_url,

                headers=headers,

                timeout=15
            )

            soup = BeautifulSoup(

                response.text,

                "html.parser"
            )

            questions = []

            for tag in soup.find_all(['h2', 'h3']):

                text = tag.get_text().strip()

                if '?' in text:

                    questions.append(text)

            if len(questions) == 0:

                raise Exception(
                    "No HR Questions Found"
                )

            return random.choice(
                questions
            )

        else:

            raise Exception(
                "No Internet"
            )

    except Exception as e:

        print("HR SCRAPER ERROR:", e)

        return random.choice(
            offline_hr_questions
        )