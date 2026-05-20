import requests
import re
import logging
from automation_utils import print_status

def scrape_page_title(url):
    """
    Scrapes the title of a webpage and returns it.
    
    Args:
        url (str): The URL of the webpage to scrape.
    """
    print_status(f"Fetching content from: {url}", "info")
    
    try:
        # Adding a basic User-Agent to look more like a real browser
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status() # Raise an error for bad status codes

        # Use regex to find the content between <title> and </title>
        # re.IGNORECASE makes it case-insensitive, re.DOTALL handles multi-line titles
        title_match = re.search(r'<title.*?>(.*?)</title>', response.text, re.IGNORECASE | re.DOTALL)
        
        if title_match:
            title = title_match.group(1).strip()
            # Clean up potential HTML entities if any (basic approach)
            title = title.replace('&amp;', '&').replace('&quot;', '"').replace('&#39;', "'")
            
            print_status(f"Page Title found: '{title}'", "success")
            logging.info(f"Scraped title from {url}: {title}")
            return title
        else:
            print_status("Could not find a <title> tag on the page.", "info")
            return None

    except requests.exceptions.RequestException as e:
        print_status(f"Request failed: {str(e)}", "error")
        return None
    except Exception as e:
        print_status(f"An unexpected error occurred: {str(e)}", "error")
        return None
