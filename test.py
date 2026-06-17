import requests

url = "http://127.0.0.1:5000/classify"

questions = [

    "What is Artificial Intelligence?",

    "Who won the cricket world cup?",

    "Solve this algebra equation",

    "Who was Ashoka?",

    "What is chemistry?"
]

for q in questions:

    response = requests.post(
        url,
        json={
            "question": q
        }
    )

    print("\nQuestion:", q)

    print(response.json())