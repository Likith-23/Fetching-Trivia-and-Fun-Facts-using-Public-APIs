import requests
import random
import html
EDUCATION_CATEGORY_ID = 9
API_URL = f"https://opentdb.com/api.php?amount=10&category=9&difficulty=easy&type=multiple"
def get_education_questions():
    response =requests.get(API_URL)
    if response.status_code == 200:
        data = response.json()
        if data["response_code"] == 0 and data['results']:
            return data["results"]
    return None
def run_quiz():
    questions = get_education_questions()
    if not questions:
        print('Failed to fetch educational questions')
        return
    score = 0
    print('Welcome to Educational Quiz')
    for i, q in enumerate(questions, 1):
        question = html.unescape(q["question"])
        correct = html.unescape(q['correct_answer'])
        incorrects = [html.unescape(a) for a  in q['incorrect_answers']]
        options = incorrects + [correct]
        random.shuffle(options)
        #display question
        print(f"Question : {question}")
        for idx, option in enumerate(options, 1):
            print(f"{idx}. {option}")
        while True:
            try:
                choice = int(input('Your Answer 1-4: '))
                if 1 <= choice <= 4:
                    break
            except ValueError:
                pass
            print('Invalid Input! Please enter between 1-4')
        if options[choice-1] == correct:
            print('Correct\n')
            score += 1
        else: 
            print(f'Incorrect answer! Correct answer: {correct}\n')
    print(f'Final Score: {score} / {len(questions)}')
    print(f'Percent: {score/len(questions)*100}%')
if __name__ == "__main__":
    run_quiz()
        