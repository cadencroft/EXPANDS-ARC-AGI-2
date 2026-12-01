import re
import ast
import json

with open("--arc-agi_training_solutions.json", "r") as file:
    solutions = json.load(file)

with open("run6 (1).log", "r", encoding="utf-8") as file:
    log_data = file.read()

# Extract every response, including blank ones
responses = re.findall(
    r"\(Begin response\)(.*?)\(End response\)",
    log_data,
    re.DOTALL
)

task_ids = list(solutions.keys())

correct = 0
incorrect = 0
blank = 0
parse_errors = 0

for i, response in enumerate(responses):

    task_id = task_ids[i]

    # Check for blank response
    if not response.strip():
        print(f"TASK {i} ({task_id}): BLANK")
        blank += 1
        continue

    # Attempt to parse response
    try:
        prediction = ast.literal_eval(response.strip())

        # Compare against ground truth
        actual = solutions[task_id][0]

        # print(actual)
        # print(prediction)

        if prediction == actual:
            print(f"TASK {i} ({task_id}): CORRECT")
            correct += 1
        else:
            print(f"TASK {i} ({task_id}): INCORRECT")
            incorrect += 1

    except (ValueError, SyntaxError):
        print(f"TASK {i} ({task_id}): PARSE ERROR")
        parse_errors += 1

print("\n===== RESULTS =====")
print(f"Correct:      {correct}")
print(f"Incorrect:    {incorrect}")
print(f"Blank:        {blank}")
print(f"Parse errors: {parse_errors}")
print(f"Total:        {len(responses)}")

if responses:
    print(f"Accuracy:     {correct / len(responses) * 100:.2f}%")

