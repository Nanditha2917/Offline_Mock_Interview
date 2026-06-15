import requests

def get_feedback(answer):

    prompt = f"""
    Analyze this HR interview answer.

    Give:
    1. Confidence score
    2. Communication quality
    3. Grammar feedback
    4. Improvements

    Answer:
    {answer}
    """

    response = requests.post(

        "http://localhost:11434/api/generate",

        json={
            "model":"phi3:mini",
            "prompt":prompt,
            "stream":False
        }
    )

    return response.json()['response']