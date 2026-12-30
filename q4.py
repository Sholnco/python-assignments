# a. Read all lines and count entries containing the word "great" (case-insensitive)
with open("feedback.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

total_feedback = len(lines)
mentions_of_great = 0

for line in lines:
    if line.lower().find("great") != -1:
        mentions_of_great += 1

# b. Write the summary to summary.txt
with open("summary.txt", "w", encoding="utf-8") as file:
    file.write("=== Workshop Feedback Summary ===\n")
    file.write(f"Total Feedback: {total_feedback}\n")
    file.write(f"Mentions of 'Great': {mentions_of_great}\n")

# c. Display the same summary neatly on the console using f-strings
print("=== Workshop Feedback Summary ===")
print(f"Total Feedback: {total_feedback}")
print(f"Mentions of 'Great': {mentions_of_great}")