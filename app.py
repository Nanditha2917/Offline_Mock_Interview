from flask import Flask, render_template, request, jsonify
import subprocess
import random
import requests
from bs4 import BeautifulSoup
import socket
import os
from scraper.hr_scraper import fetch_hr_question
from vlsi_questions import vlsi_questions
from verilog_questions import verilog_questions
from flowchart_questions import flowchart_questions

import random

app = Flask(__name__)

coding_round = 0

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
# OFFLINE APTITUDE QUESTIONS
# =========================================================

offline_aptitude = [

    {
        "question":
        "A train 240 m long crosses a pole in 24 seconds. Find the speed of the train.",

        "options":
        [
            "A) 36 km/hr",
            "B) 24 km/hr",
            "C) 48 km/hr",
            "D) 60 km/hr"
        ],

        "answer":
        "A) 36 km/hr"
    },

    {
        "question":
        "Find the next term: 5, 11, 23, 47, ?",

        "options":
        [
            "A) 95",
            "B) 96",
            "C) 97",
            "D) 99"
        ],

        "answer":
        "A) 95"
    },

    {
        "question":
        "A man sells an article at 20% profit. If cost price is ₹450, find selling price.",

        "options":
        [
            "A) 500",
            "B) 520",
            "C) 540",
            "D) 560"
        ],

        "answer":
        "C) 540"
    }

]


# =========================================================
# OFFLINE CODING QUESTIONS
# =========================================================

offline_questions = [

    {
        "title": "Two Sum",

        "difficulty": "Easy",

        "description":
        "Find two numbers whose sum equals target.",

        "sample_input":
        "[2,7,11,15]\n9",

        "sample_output":
        "[0,1]",

        "link":
        "offline"
    },

    {
        "title": "Maximum Subarray",

        "difficulty": "Medium",

        "description":
        "Find contiguous subarray with maximum sum.",

        "sample_input":
        "[-2,1,-3,4,-1,2,1,-5,4]",

        "sample_output":
        "6",

        "link":
        "offline"
    },

    {
        "title": "Merge Sorted Array",

        "difficulty": "Hard",

        "description":
        "Merge two sorted arrays.",

        "sample_input":
        "[1,2,3]\n[2,5,6]",

        "sample_output":
        "[1,2,2,3,5,6]",

        "link":
        "offline"
    }

]


# =========================================================
# HOME
# =========================================================

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')


# =========================================================
# TECHNICAL ROUND
# =========================================================




# =========================================================
# TECHNICAL ROUND
# =========================================================

@app.route('/technical')
def technical():
    return render_template('technical.html')


@app.route('/get_technical_question')
def get_technical_question():

    try:

        # ==========================================
        # 30% FLOWCHART QUESTION
        # ==========================================

        flowchart_mode = random.randint(1,10) <= 3

        if flowchart_mode:

            question = random.choice(
                flowchart_questions
            )

            return jsonify({

                "question":
                question["question"],

                "type":
                "flowchart"

            })

        # ==========================================
        # NORMAL TECHNICAL QUESTION
        # ==========================================

        if internet_available():

            print("ONLINE TECHNICAL MODE")

            url = "https://www.geeksforgeeks.org/oops-interview-questions/"

            headers = {
                "User-Agent": "Mozilla/5.0"
            }

            response = requests.get(
                url,
                headers=headers,
                timeout=10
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
                raise Exception("No Questions Found")

            question = random.choice(
                questions
            )

        else:

            raise Exception(
                "No Internet"
            )

    except Exception as e:

        print("Technical Error:", e)

        backup_questions = [

            "What is polymorphism?",
            "Explain inheritance",
            "What is encapsulation?",
            "Difference between list and tuple?",
            "What is constructor?"
        ]

        question = random.choice(
            backup_questions
        )

    return jsonify({

        "question":
        question,

        "type":
        "technical"

    })


# =========================================================
# AI TECHNICAL EVALUATION
# =========================================================

@app.route('/evaluate_answer', methods=['POST'])
def evaluate_answer():

    try:

        data = request.get_json()

        question = data['question']
        answer = data['answer']

        prompt = f"""

You are an AI Technical Interview Evaluator.

Question:
{question}

Candidate Answer:
{answer}

Evaluate:

1. Correct or Wrong
2. Score out of 10
3. Correct Answer
4. Technical Feedback
5. Communication Feedback

Keep answer short.

"""

        response = requests.post(

            "http://localhost:11434/api/generate",

            json={
                "model": "phi3:mini",
                "prompt": prompt,
                "stream": False
            },

            timeout=60
        )

        result = response.json()['response']

        return jsonify({
            "feedback": result
        })

    except Exception as e:

        print("AI Error:", e)

        return jsonify({
            "feedback": "AI evaluation failed"
        })


# =========================================================
# CODING ROUND
# =========================================================

@app.route('/coding')
def coding():
    return render_template('coding.html')

@app.route('/get_coding_question')
def get_coding_question():

    global coding_round

    try:

        if coding_round % 3 == 0:

            required_level = 1
            required_difficulty = "Easy"

        elif coding_round % 3 == 1:

            required_level = 2
            required_difficulty = "Medium"

        else:

            required_level = 3
            required_difficulty = "Hard"

        coding_round += 1

        # ============================================
        # ONLINE MODE
        # ============================================

        if internet_available():

            print("ONLINE CODING MODE")

            url = "https://leetcode.com/api/problems/all/"

            headers = {
                "User-Agent": "Mozilla/5.0"
            }

            response = requests.get(
                url,
                headers=headers,
                timeout=10
            )

            data = response.json()

            questions = data.get(
                'stat_status_pairs',
                []
            )

            free_questions = [

                q for q in questions

                if q.get('paid_only') == False
            ]

            filtered_questions = [

                q for q in free_questions

                if q.get(
                    'difficulty',
                    {}
                ).get('level') == required_level
            ]

            if len(filtered_questions) == 0:

                raise Exception(
                    "No Coding Questions"
                )

            random_question = random.choice(
                filtered_questions
            )

            title = random_question['stat'][
                'question__title'
            ]

            title_slug = random_question['stat'][
                'question__title_slug'
            ]

            graphql_url = "https://leetcode.com/graphql"

            query = """
            query getQuestionDetail($titleSlug: String!) {

              question(titleSlug: $titleSlug) {

                content
                sampleTestCase

              }

            }
            """

            variables = {
                "titleSlug": title_slug
            }

            graphql_response = requests.post(

                graphql_url,

                json={
                    "query": query,
                    "variables": variables
                },

                headers=headers,
                timeout=10
            )

            question_data = graphql_response.json()

            if (
                'data' not in question_data
                or
                question_data['data']['question']
                is None
            ):

                raise Exception(
                    "GraphQL Failed"
                )

            question = question_data[
                'data'
            ]['question']

            description = question[
                'content'
            ]

            sample_input = question[
                'sampleTestCase'
            ]

            return jsonify({

                "title": title,

                "difficulty":
                required_difficulty,

                "description":
                description,

                "sample_input":
                sample_input,

                "sample_output":
                "Check problem statement",

                "link":
                f"https://leetcode.com/problems/{title_slug}/"

            })

        else:

            raise Exception(
                "No Internet"
            )

    except Exception as e:

        print("Coding Error:", e)

        filtered_offline = [

            q for q in offline_questions

            if q['difficulty']
            == required_difficulty
        ]

        question = random.choice(
            filtered_offline
        )

        return jsonify(question)


# =========================================================
# RUN CODE
# =========================================================

@app.route('/run_code', methods=['POST'])
def run_code():

    try:

        data = request.get_json()

        code = data['code']

        language = data['language']

        # =====================================
        # PYTHON
        # =====================================

        if language == "python":

            filename = "temp.py"

            with open(filename, "w",
                      encoding="utf-8") as f:

                f.write(code)

            result = subprocess.run(

                ['python', filename],

                capture_output=True,
                text=True,
                timeout=10
            )

        # =====================================
        # JAVASCRIPT
        # =====================================

        elif language == "javascript":

            filename = "temp.js"

            with open(filename, "w",
                      encoding="utf-8") as f:

                f.write(code)

            result = subprocess.run(

                ['node', filename],

                capture_output=True,
                text=True,
                timeout=10
            )

        # =====================================
        # C++
        # =====================================

        elif language == "cpp":

            filename = "temp.cpp"

            with open(filename, "w",
                      encoding="utf-8") as f:

                f.write(code)

            compile_result = subprocess.run(

                ['g++', filename, '-o', 'temp'],

                capture_output=True,
                text=True
            )

            if compile_result.stderr:

                return jsonify({
                    "output":
                    compile_result.stderr
                })

            result = subprocess.run(

                ['temp.exe'],

                capture_output=True,
                text=True,
                timeout=10,
                shell=True
            )

        # =====================================
        # JAVA
        # =====================================

        elif language == "java":

            filename = "Main.java"

            with open(filename, "w",
                      encoding="utf-8") as f:

                f.write(code)

            compile_result = subprocess.run(

                ['javac', filename],

                capture_output=True,
                text=True
            )

            if compile_result.stderr:

                return jsonify({
                    "output":
                    compile_result.stderr
                })

            result = subprocess.run(

                ['java', 'Main'],

                capture_output=True,
                text=True,
                timeout=10
            )

        # =====================================
        # C
        # =====================================

        elif language == "c":

            filename = "temp.c"

            with open(filename, "w",
                      encoding="utf-8") as f:

                f.write(code)

            compile_result = subprocess.run(

                ['gcc', filename, '-o', 'temp'],

                capture_output=True,
                text=True
            )

            if compile_result.stderr:

                return jsonify({
                    "output":
                    compile_result.stderr
                })

            result = subprocess.run(

                ['temp.exe'],

                capture_output=True,
                text=True,
                timeout=10,
                shell=True
            )

        else:

            return jsonify({
                "output":
                "Unsupported Language"
            })

        output = result.stdout + result.stderr

        if output.strip() == "":

            output = "Code Executed Successfully"

        return jsonify({
            "output": output
        })

    except subprocess.TimeoutExpired:

        return jsonify({
            "output":
            "Time Limit Exceeded"
        })

    except Exception as e:

        return jsonify({
            "output": str(e)
        })

# =========================================================
# APTITUDE ROUND
# =========================================================

@app.route('/aptitude')
def aptitude():
    return render_template('aptitude.html')


@app.route('/get_aptitude')
def get_aptitude():

    try:

        if internet_available():

            print("ONLINE APTITUDE MODE")

            aptitude_urls = [

                "https://www.indiabix.com/aptitude/time-and-distance/",

                "https://www.indiabix.com/aptitude/profit-and-loss/",

                "https://www.indiabix.com/aptitude/time-and-work/",

                "https://www.indiabix.com/aptitude/probability/"
            ]

            selected_url = random.choice(
                aptitude_urls
            )

            headers = {
                "User-Agent": "Mozilla/5.0"
            }

            response = requests.get(

                selected_url,

                headers=headers,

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

            if len(questions) == 0:

                raise Exception(
                    "No Aptitude Questions"
                )

            random_q = random.choice(
                questions
            )

            question_tag = random_q.find(

                "div",

                class_="bix-td-qtxt"
            )

            if question_tag is None:

                raise Exception(
                    "Question Missing"
                )

            question = question_tag.text.strip()

            options = []

            option_tags = random_q.find_all(

                "div",

                class_="bix-opt-row"
            )

            labels = [
                "A",
                "B",
                "C",
                "D"
            ]

            for i, opt in enumerate(option_tags):

                text = opt.text.strip()

                text = " ".join(
                    text.split()
                )

                options.append(
                    labels[i] + ") " + text
                )

            if len(options) == 0:

                raise Exception(
                    "No Options"
                )

            return jsonify({

                "question":
                question,

                "options":
                options,

                "answer":
                options[0]

            })

        else:

            raise Exception(
                "No Internet"
            )

    except Exception as e:

        print("Aptitude Error:", e)

        question = random.choice(
            offline_aptitude
        )

        return jsonify(question)


# =========================================================
# HR ROUND
# =========================================================

@app.route('/hr')
def hr():
    return render_template('hr.html')


# =========================================================
# GET HR QUESTION
# =========================================================

@app.route('/get_hr_question')
def get_hr_question():

    question = fetch_hr_question()

    return jsonify({
        "question": question
    })


# =========================================================
# HR AI FEEDBACK
# =========================================================

@app.route('/hr_feedback', methods=['POST'])
def hr_feedback():

    try:

        data = request.get_json()

        question = data.get(
            'question',
            ''
        )

        answer = data.get(
            'answer',
            ''
        )

        prompt = f"""

You are an HR Interview Evaluator.

Question:
{question}

Candidate Answer:
{answer}

Evaluate:

1. Confidence
2. Communication
3. Sentence Framing
4. Grammar
5. Voice Modulation
6. HR Performance Score out of 10
7. Correct HR Answer

Keep answer short.

"""

        response = requests.post(

            "http://localhost:11434/api/generate",

            json={

                "model": "phi3:mini",

                "prompt": prompt,

                "stream": False

            },

            timeout=60
        )

        result = response.json()['response']

        return jsonify({
            "feedback": result
        })

    except Exception as e:

        print("HR Error:", e)

        return jsonify({

            "feedback":
            "HR evaluation failed"

        })
   # =========================================================
# VLSI THEORY ROUND
# =========================================================

# =========================================================
# HARDWARE DASHBOARD
# =========================================================

@app.route('/hardware_dashboard')
def hardware_dashboard():

    return render_template(
        'hardware_dashboard.html'
    )


# =========================================================
# VLSI THEORY ROUND
# =========================================================

@app.route('/vlsi_theory')
def vlsi_theory():

    return render_template(
        'vlsi_theory.html'
    )


@app.route('/get_vlsi_question')
def get_vlsi_question():

    question = random.choice(
        vlsi_questions
    )

    return jsonify({

        "question":
        question["question"],

        "answer":
        question["answer"]

    })


@app.route('/check_vlsi_answer', methods=['POST'])
def check_vlsi_answer():

    data = request.json

    return jsonify({

        "result":
        "Answer Submitted",

        "correct_answer":
        data['correct_answer']

    })


# =========================================================
# VLSI CODING ROUND
# =========================================================

@app.route('/vlsi_coding')
def vlsi_coding():

    return render_template(
        'vlsi_coding.html'
    )


@app.route('/get_verilog_question')
def get_verilog_question():

    question = random.choice(
        verilog_questions
    )

    return jsonify({

        "question":
        question["question"],

        "answer":
        question["answer"]

    })


@app.route('/check_verilog_code', methods=['POST'])
def check_verilog_code():

    data = request.json

    return jsonify({

        "result":
        "Code Submitted",

        "correct_code":
        data['correct_code']

    })


# =========================================================
# HARDWARE SIMULATION
# =========================================================

@app.route('/hardware_simulation')
def hardware_simulation():

    return render_template(
        'hardware_simulation.html'
    )


# =========================================================
# FLOWCHART QUESTION
# =========================================================

@app.route('/get_flowchart_question')
def get_flowchart_question():

    question = random.choice(
        flowchart_questions
    )

    return jsonify(question)
# =========================================================
# MAIN
# =========================================================

if __name__ == '__main__':

    app.run(
        debug=True
    )