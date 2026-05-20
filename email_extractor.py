import re
import os
import logging
from automation_utils import print_status

def extract_emails(input_file, output_file):
    """
    Extracts all email addresses from a text file and saves them to another file.
    
    Args:
        input_file (str): Path to the source text file.
        output_file (str): Path where extracted emails will be saved.
    """
    if not os.path.exists(input_file):
        print_status(f"Input file '{input_file}' not found.", "error")
        return

    # Regular expression for a standard email address
    email_regex = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            content = f.read()

        emails = re.findall(email_regex, content)
        
        # Remove duplicates while preserving order
        unique_emails = list(dict.fromkeys(emails))

        if not unique_emails:
            print_status("No email addresses found in the file.", "info")
            return 0

        with open(output_file, 'w', encoding='utf-8') as f:
            for email in unique_emails:
                f.write(f"{email}\n")

        print_status(f"Extracted {len(unique_emails)} unique emails to '{output_file}'.", "success")
        logging.info(f"Emails extracted from {input_file} to {output_file}")
        return len(unique_emails)

    except Exception as e:
        print_status(f"An error occurred during extraction: {str(e)}", "error")
        return 0
