# Email Extractor (Task Automation)

A Python automation script built as **Task** for the **CodeAlpha Python Programming Internship** to extract and deduplicate email addresses from text files.

## Features
- Verifies target `.txt` file existence in the working directory using `os.path.exists()`.
- Extracts all valid email patterns using Python's `re` (regular expressions) module.
- Automatically removes duplicate email addresses while preserving original order.
- Saves the clean list of extracted emails to `extracted_emails.txt` and displays a summary in the console.

## How to Run
```bash
python "email_tracker.py"
