import os
import shutil
from file_organizer import organize_files
from email_extractor import extract_emails
from web_scraper import scrape_page_title
from automation_utils import print_status

def setup_test_data():
    """Creates dummy data for testing."""
    print_status("Setting up test data...", "info")
    
    # 1. Setup for File Organizer
    test_folder = "test_data_dir"
    if not os.path.exists(test_folder):
        os.makedirs(test_folder)
    
    # Create some dummy .jpg files
    for i in range(3):
        with open(os.path.join(test_folder, f"photo_{i}.jpg"), "w") as f:
            f.write("dummy image data")
    
    # Create some other files that shouldn't be moved
    with open(os.path.join(test_folder, "notes.txt"), "w") as f:
        f.write("these notes should stay here")

    # 2. Setup for Email Extractor
    email_file = "test_emails.txt"
    with open(email_file, "w") as f:
        f.write("Hello, contact me at john.doe@example.com or support@company.org.\n")
        f.write("Random text here with another email: dev-team@project.net!")

    return test_folder, email_file

def run_tests():
    test_folder, email_file = setup_test_data()
    dest_folder = "organized_images"

    print_status("\n--- Testing File Organizer ---", "info")
    organize_files(test_folder, ".jpg", dest_folder)

    print_status("\n--- Testing Email Extractor ---", "info")
    extract_emails(email_file, "final_emails.txt")

    print_status("\n--- Testing Web Scraper ---", "info")
    scrape_page_title("https://www.python.org")

    print_status("\n--- Cleanup ---", "info")
    # Clean up test directories (uncomment if you want to auto-delete)
    # shutil.rmtree(test_folder)
    # shutil.rmtree(dest_folder)
    # os.remove(email_file)
    print_status("Tests completed. Check 'organized_images' and 'final_emails.txt'.", "success")

if __name__ == "__main__":
    run_tests()
