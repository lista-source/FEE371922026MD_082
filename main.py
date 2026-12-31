import csv, json, re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as pyplot
import pandas

FALLBACK = "Sorry, I don't know that one yet. Please ask at the student help desk."

with open("intents.json") as intents_file:
    INTENTS = json.load(intents_file)

def match(question, use_synonyms=False):
    """Return the intent with the most keyword hits, or 'fallback' if none."""
    cleaned_question = question.lower().replace("-", "")
    words = set(re.findall(r"[a-z]+", cleaned_question))
    best_intent, best_score = "fallback", 0
    for intent_name, intent_details in INTENTS.items():
        keywords = intent_details["keywords"]
        if use_synonyms:
            keywords = keywords + intent_details["synonyms"]
        score = len(words & set(keywords))
        if score > best_score:
            best_intent, best_score = intent_name, score
    return best_intent

def reply(question, use_synonyms=True):
    intent_name = match(question, use_synonyms)
    if intent_name == "fallback":
        with open("unanswered.txt", "a") as log_file:
            log_file.write(question + "\n")
        return FALLBACK
    return INTENTS[intent_name]["response"]

def evaluate(use_synonyms):
    with open("test_questions.csv") as questions_file:
        rows = list(csv.DictReader(questions_file))
    results, wrong_answers = {}, []
    for row in rows:
        question = row["question"]
        expected = row["expected"]
        predicted = match(question, use_synonyms)
        results.setdefault(expected, []).append(predicted == expected)
        if predicted != expected:
            wrong_answers.append((question, expected, predicted))
    accuracy = {}
    total_correct = 0
    for intent_name, marks in results.items():
        accuracy[intent_name] = 100 * sum(marks) / len(marks)
        total_correct += sum(marks)
    return accuracy, total_correct, len(rows), wrong_answers

def print_results(label, results):
    accuracy, total_correct, total_questions, wrong_answers = results
    percentage = 100 * total_correct / total_questions
    print(f"{label}: {total_correct}/{total_questions} = {percentage:.1f}%")
    print({intent_name: round(value, 1) for intent_name, value in accuracy.items()})
    for wrong_answer in wrong_answers:
        print("  missed:", wrong_answer)
def test():
    keyword_results = evaluate(False)
    synonym_results = evaluate(True)
    print_results("Keywords", keyword_results)
    print_results("With synonyms", synonym_results)

    table = pandas.DataFrame({"Keywords only": keyword_results[0],
                              "With synonyms": synonym_results[0]})
    table.plot.bar(rot=0, figsize=(8, 4.5), ylim=(0, 115), width=0.8)
    axes = pyplot.gca()
    for bars in axes.containers:
        axes.bar_label(bars, fmt="%.0f%%")
    pyplot.xlabel("Intent")
    pyplot.ylabel("Accuracy (%)")
    pyplot.title("Intent accuracy by intent")
    pyplot.legend(ncol=2)
    pyplot.tight_layout()
    pyplot.savefig("accuracy.png", dpi=150)
    print("Chart saved as accuracy.png")

def chat():
    print("Campus helpdesk chatbot. Type 'quit' to exit.")
    print("Note: Unanswered questions are saved.Do not type or include personal details.")
    while True:
        question = input("You: ").strip()
        if question.lower() == "quit":
            break
        print("Bot:", reply(question))

if __name__ == "__main__":
    while True:
        choice = input("Type 1 to chat, 2 to test, or 3 to exit: ").strip()
        if choice == "1":
            chat()
        elif choice == "2":
            test()
        elif choice == "3":
            break
        else:
            print("Please type 1, 2 or 3.")
