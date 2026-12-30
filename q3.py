# a. Place the file-reading code inside a try block
try:
    with open("feedback.txt", "r", encoding="utf-8") as file:
        print("Reading feedback.txt:")
        for line in file:
            print(line.strip())

# b. Handle specific file errors with specific messages
except FileNotFoundError:
    print("File not found. Please create feedback.txt first.")
except PermissionError:
    print("Permission denied. Close the file and try again.")

# c. Always print this message, whether the file opened or not
finally:
    print("Operation completed.")