import re

# Input file jisme text hoga
input_file = "input.txt"

# Output file jisme emails save honge
output_file = "emails.txt"

# File read karna
with open(input_file, "r") as file:
    text = file.read()

# Email pattern (regex)
pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

# Sare emails find karna
emails = re.findall(pattern, text)

# Unique emails rakhna (optional)
emails = list(set(emails))

# Output file me likhna
with open(output_file, "w") as file:
    for email in emails:
        file.write(email + "\n")

print("Emails extracted successfully!")
print("Total emails found:", len(emails))