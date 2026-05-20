# Python Automation Suite 🚀

A modular, professional-grade automation toolkit developed in Python. This project demonstrates real-world task automation using core Python libraries and modern coding standards.

## 📋 Features

This suite includes three primary automation modules:
1.  **Smart File Organizer**: Automatically sorts and moves files based on their extensions.
2.  **Data Extraction (Email Extractor)**: Efficiently scans text files using regular expressions to extract unique email addresses.
3.  **Web Title Scraper**: Fetches live webpage content to extract and log page titles.

## 🛠️ Technology Stack
- **Language**: Python 3.x
- **Core Libraries**: `os`, `shutil`, `re`, `argparse`, `logging`
- **External Libraries**: `requests` (for web interaction)

## 🚀 Installation

1.  **Clone or download** the project to your local machine.
2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## 📖 Usage

The project uses a clean CLI interface with subcommands.

### 1. Organize Files
```bash
python main.py organize --folder ./path/to/source --ext .jpg --dest ./path/to/destination
```

### 2. Extract Emails
```bash
python main.py extract --input notes.txt --output results.txt
```

### 3. Scrape Web Page Title
```bash
python main.py scrape --url https://www.example.com
```

## 🧪 Testing the Project
Run the included test script to see all modules in action with sample data:
```bash
python test_automation.py
```

## 📂 Project Structure
- `main.py`: Entry point for the CLI application.
- `file_organizer.py`: Logic for moving and organizing files.
- `email_extractor.py`: Logic for email pattern matching.
- `web_scraper.py`: Logic for fetching and parsing web titles.
- `automation_utils.py`: Shared utilities (logging, coloring, path checks).
- `automation.log`: Automatically generated log file tracking all operations.

---
*Developed as part of an Internship Project.*
