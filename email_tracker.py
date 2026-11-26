import re
import os

# taking input from user, file name(.txt )
input_file = input("Enter the .txt file name: ").strip()
output_file = "extracted_emails.txt"

# check the file are save  in folder
if not os.path.exists(input_file):
    print(f"Error: '{input_file}' file nahi mili! h  file ko isi folder mein rakhe.")
else:
    # read text file 
    with open(input_file, "r", encoding="utf-8") as file:
        content = file.read()

    # find the all valid emails 
    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    emails = re.findall(email_pattern, content)

    # 3. remove the duplicate emails 
    unique_emails = list(dict.fromkeys(emails))

    # 4. valid emails are save new file 
    with open(output_file, "w", encoding="utf-8") as out_file:
        for email in unique_emails:
            out_file.write(email + "\n")

    print(f"\nSuccess! Total {len(unique_emails)} emails extracted and saved to '{output_file}':")
    for email in unique_emails:
        print("-", email)