raw_feedback = " THE SPEAKER WAS GREAT but THE ROOM WAS COLD "

# a. Remove leading/trailing spaces and convert to lowercase
cleaned = raw_feedback.strip().lower()
print(cleaned)

# b. Replace "speaker" with "presenter", then remove extra internal spaces
standardized = cleaned.replace("speaker", "presenter")
standardized = " ".join(standardized.split())
print(standardized)

# c. Convert to title case and display with an f-string
final_feedback = standardized.title()
print(f"Cleaned feedback: {final_feedback}")
