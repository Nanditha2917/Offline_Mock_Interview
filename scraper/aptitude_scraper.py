import requests
from bs4 import BeautifulSoup
import random
import socket

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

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
# OFFLINE QUESTIONS
# =========================================================

offline_questions = [

    {
        "question":
        "What is 10 + 20 ?",

        "options":
        [
            "A) 10",
            "B) 20",
            "C) 30",
            "D) 40"
        ],

        "answer":
        "C"
    },

    {
        "question":
        "Find the next number: 2, 4, 8, 16, ?",

        "options":
        [
            "A) 18",
            "B) 24",
            "C) 32",
            "D) 64"
        ],

        "answer":
        "C"
    },

    {
        "question":
        "If TRAIN = GIZRM, then APPLE = ?",

        "options":
        [
            "A) ZKKOV",
            "B) ZOOOV",
            "C) ZKKLE",
            "D) APPLE"
        ],

        "answer":
        "A"
    },

    {
        "question":
        "A shop gives 10% discount on ₹1000. Final price?",

        "options":
        [
            "A) 1000",
            "B) 900",
            "C) 800",
            "D) 700"
        ],

        "answer":
        "B"
    }

]


# =========================================================
# INDIABIX SCRAPER
# =========================================================

def get_online_question():

    url = "https://www.indiabix.com/aptitude/questions-and-answers/"

    response = requests.get(
        url,
        headers=HEADERS,
        timeout=10
    )

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )

    questions = soup.find_all(
        "div",
        class_="bix-div-container"
    )

    if not questions:
        raise Exception("No Questions Found")

    random_question = random.choice(questions)

    # QUESTION

    question_tag = random_question.find(
        "div",
        class_="bix-td-qtxt"
    )

    question = question_tag.text.strip()

    # OPTIONS

    options = []

    option_tags = random_question.find_all(
        "div",
        class_="bix-opt-row"
    )

    for opt in option_tags:

        text = opt.text.strip()

        text = " ".join(text.split())

        options.append(text)

    # ANSWER

    answer = "A"

    answer_tag = random_question.find(
        "input",
        class_="jq-hdnakq"

    )

    if answer_tag:

        answer = answer_tag.get("value", "A")

    return {
        "question": question,
        "options": options,
        "answer": answer
    }


# =========================================================
# MAIN FUNCTION
# =========================================================

def get_aptitude_question():

    try:

        # =====================================
        # ONLINE MODE
        # =====================================

        if internet_available():

            print("ONLINE MODE")

            return get_online_question()

        # =====================================
        # OFFLINE MODE
        # =====================================

        else:

            print("OFFLINE MODE")

            return random.choice(
                offline_questions
            )

    except Exception as e:

        print("SCRAPER ERROR:", e)

        return random.choice(
            offline_questions
        )