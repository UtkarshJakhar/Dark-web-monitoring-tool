# First, you need to install the necessary libraries.
# Open your terminal and run these commands:
# pip install "requests[socks]"
# pip install beautifulsoup4

import requests
import bs4 # Import Beautiful Soup for parsing
import sys # Import sys to exit the script gracefully
from datetime import datetime

def test_tor_connection(session):
    """Tests the connection to the Tor proxy by checking the exit IP."""
    try:
        print("Testing Tor connection...")
        # This is a standard site for checking if you're using Tor.
        response = session.get("https://check.torproject.org/api/ip", timeout=30)
        response.raise_for_status()
        # The response text will be something like: {"IP":"1.2.3.4","IsTor":true}
        print(f"Tor connection successful! Your exit IP is: {response.json()['IP']}")
        return True
    except Exception as e:
        print("\n--- TOR CONNECTION FAILED ---")
        print(f"Error: {e}")
        print("\nThis usually means one of two things:")
        print("1. The Tor Browser is not open and connected.")
        print("2. A firewall (like Windows Defender) is blocking Python from connecting to the Tor proxy.")
        return False

def scrape_and_search(session, url, keywords):
    """
    Scrapes a .onion site and searches for specified keywords.

    Args:
        session: The configured requests.Session object that uses Tor.
        url (str): The URL of the .onion website to scrape.
        keywords (list): A list of keywords to search for.

    Returns:
        list: A list of keywords that were found, or an empty list.
    """
    found_keywords_list = []
    try:
        print(f"Attempting to connect to {url}...")
        response = session.get(url, timeout=60)
        response.raise_for_status()

        print("Connection successful. Parsing content...")
        soup = bs4.BeautifulSoup(response.text, 'html.parser')

        text_content = soup.get_text()

        for keyword in keywords:
            if keyword.lower() in text_content.lower():
                print(f"  [+] Keyword '{keyword}' FOUND on {url}")
                found_keywords_list.append(keyword)

        if not found_keywords_list:
            print("  [-] No target keywords found on this site.")

    except Exception as e:
        print(f"  [!] Error scraping {url}: {e}")
    
    return found_keywords_list

# This block ensures the code only runs when the script is executed directly
if __name__ == "__main__":
    print("Initializing Tor connection...")
    
    session = requests.session()
    session.proxies = {
        'http': 'socks5h://127.0.0.1:9150',
        'https': 'socks5h://127.0.0.1:9150'
    }

    if not test_tor_connection(session):
        sys.exit(1)

    # --- LIST OF SITES TO SCRAPE ---
    # NOTE: .onion sites are often unstable and may be offline.
    sites = [
        ("Facebook Onion", "https://www.facebookwkhpilnemxj7asaniu7vnjjbiltxjqhye3mhbshg7kx5tfyd.onion/"),
        ("DuckDuckGo Onion", "https://duckduckgogg42xjoc72x3sjasowoarfbgcmvfimaftt6twagswzczad.onion/"),
        ("Ahmia Search", "http://juhanurmihxlp77nkq76byazcldy2hlmovfu2epvl5ankdibsot4csyd.onion/"),
        ("Exploit.in", "http://exploitivzcm5dawzhe6c32bbylyeebjvh5dyvsvb51kuz5ptmunkmqd.onion/"),
        ("Deep Answers", "http://deepa2k014ur4wkzpmjf5rf71vsflzisslnrnr2n7qoaebav4j6w7zyd.onion/")
    ]

    # --- LIST OF KEYWORDS TO SEARCH FOR ---
    keywords = [
        'password', 'leak', 'breach', 'exploit', 'database', 'credentials', 
        'username', 'email', 'credit card', 'dump', 'compromised', 
        'vulnerability', 'login', 'private key', 'ssn'
    ]

    # --- MAIN SCRAPING LOOP ---
    output_filename = "scraping_results.txt"
    with open(output_filename, "w", encoding="utf-8") as f:
        f.write(f"--- Onion Scraper Results ---\n")
        f.write(f"Scan started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

        for name, url in sites:
            print(f"\n--- Scraping '{name}' ---")
            found_keywords = scrape_and_search(session, url, keywords)
            
            # If any keywords were found, write them to the file
            if found_keywords:
                f.write(f"Found on '{name}' ({url}):\n")
                for keyword in found_keywords:
                    f.write(f"  - {keyword}\n")
                f.write("\n")

    print(f"\n--- Scraping complete. Results saved to {output_filename} ---")

