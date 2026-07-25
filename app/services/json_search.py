import json

def load_questions():
    with open("app/data/questions.json", "r") as file:
        questions = json.load(file)

    return questions

def search_questions(question: str):
    questions = load_questions()

    for item in questions:
        if question.lower() in item["question"].lower():
            return{
                "question": item["question"],
                "answer": item["answer"],
                "success": True,
            }

    return {
        "question": question,
        "answer": "Question not found.",
        "success": False
    }