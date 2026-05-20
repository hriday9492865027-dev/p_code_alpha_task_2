import argparse
import sys
from automation_utils import setup_logging, print_status, Color
from file_organizer import organize_files
from email_extractor import extract_emails
from web_scraper import scrape_page_title

def main():
    # Setup logging to both file and console
    setup_logging()

    parser = argparse.ArgumentParser(
        description="Python Automation Suite - A collection of tools for everyday tasks.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=f"""
{Color.BOLD}Examples of usage:{Color.END}
  python main.py organize --folder ./downloads --ext .jpg --dest ./images
  python main.py extract --input data.txt --output emails.txt
  python main.py scrape --url https://www.python.org
        """
    )

    subparsers = parser.add_subparsers(dest="command", help="Available automation tasks")

    # Organizer Subcommand
    org_parser = subparsers.add_parser("organize", help="Organize files by extension")
    org_parser.add_argument("--folder", required=True, help="Folder to organize")
    org_parser.add_argument("--ext", required=True, help="Extension to move (e.g., .jpg)")
    org_parser.add_argument("--dest", required=True, help="Destination folder")

    # Extractor Subcommand
    ext_parser = subparsers.add_parser("extract", help="Extract emails from a text file")
    ext_parser.add_argument("--input", required=True, help="Input text file")
    ext_parser.add_argument("--output", default="extracted_emails.txt", help="Output file (default: extracted_emails.txt)")

    # Scraper Subcommand
    scr_parser = subparsers.add_parser("scrape", help="Scrape the title of a webpage")
    scr_parser.add_argument("--url", required=True, help="URL of the webpage")

    args = parser.parse_args()

    print(f"\n{Color.BOLD}{Color.PURPLE}--- Python Automation Suite ---{Color.END}")

    if args.command == "organize":
        organize_files(args.folder, args.ext, args.dest)
    elif args.command == "extract":
        extract_emails(args.input, args.output)
    elif args.command == "scrape":
        scrape_page_title(args.url)
    else:
        parser.print_help()
    
    print(f"{Color.PURPLE}--------------------------------{Color.END}\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Color.RED}Operation cancelled by user.{Color.END}")
        sys.exit(0)
