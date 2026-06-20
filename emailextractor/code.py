import re

# Open and read the input file
file = open("file.txt", "r")
content = file.read()
file.close()

# Find all email addresses
emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]+', content)

# Save emails to a new file
output_file = open("emails.txt", "w")

for email in emails:
    output_file.write(email + "\n")

output_file.close()

print("Email addresses extracted successfully!")

print("\nExtracted Emails:")
for email in emails:
    print(email)