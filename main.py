
import re

try:
    # Read input file
    with open("input.txt", "r", encoding="utf-8") as file:
        content = file.read()

    # Define email pattern
    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

    # Extract email addresses
    emails = re.findall(pattern, content)

    # Remove duplicate emails
    emails = list(dict.fromkeys(emails))

    # Save extracted emails
    with open("emails.txt", "w", encoding="utf-8") as file:
        for email in emails:
            file.write(email + "\n")

    if emails:
        print("Email extraction successful!")
        print("Total unique emails:", len(emails))
        print("Emails saved in emails.txt")
    else:
        print("No email addresses found.")

except FileNotFoundError:
    print("Error: input.txt file not found.")

except Exception as e:
    print("An error occurred:", e)