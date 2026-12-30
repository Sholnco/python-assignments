# a. Write three cleaned feedback messages to feedback.txt, one per line
feedback_list = [
    "The Presenter Was Great But The Room Was Cold",
    "The Workshop Was Informative And Well Organized",
    "The Examples Helped Me Understand The Topic Better"
]

with open("feedback.txt", "w", encoding="utf-8") as file:
    for feedback in feedback_list:
        file.write(feedback + "\n")
print("Feedback written to file.")

# b. Read feedback.txt and print all lines one by one
with open("feedback.txt", "r", encoding="utf-8") as file:
    print("\nCurrent feedback in file:")
    for line in file:
        print(line.strip())

# c. Append one more feedback message, then read and print the full list again
with open("feedback.txt", "a", encoding="utf-8") as file:
    file.write("The Session Could Include More Practical Examples\n")
print("\nOne more feedback appended.")

with open("feedback.txt", "r", encoding="utf-8") as file:
    print("\nUpdated feedback in file:")
    for line in file:
        print(line.strip())