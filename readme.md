Dark Web Threat Monitor
=======================

A Python-based web scraper designed to monitor specified Tor Onion Services (`.onion` websites) for keywords related to security threats, data leaks, and other vulnerabilities. The script routes its traffic through the Tor network to access these sites and saves any findings to a local text file.

Features
--------

-   **Anonymous Scraping:** Utilizes the Tor network via a SOCKS proxy to access `.onion` sites anonymously.

-   **Keyword Searching:** Scans the full text content of websites for a customizable list of keywords.

-   **File Logging:** Automatically saves positive findings, including the site name, URL, and keywords found, to a timestamped log file (`scraping_results.txt`).

-   **Connection Testing:** Includes a pre-run check to ensure the Tor connection is active before starting the scraping process.

-   **Error Handling:** Gracefully handles connection errors for `.onion` sites that are offline or unreliable.

How It Works
------------

The script uses the Python `requests` library configured to route all its traffic through a local Tor SOCKS proxy, typically provided by the Tor Browser.

1.  **Proxy Setup:** The script directs all HTTP and HTTPS traffic to `socks5h://127.0.0.1:9150`. The `socks5h` protocol ensures that DNS resolution for `.onion` addresses is handled by the Tor proxy, not the local system.

2.  **Connection Test:** Before scraping, it connects to `check.torproject.org` to verify that the Tor connection is live and determines the exit IP address.

3.  **Scraping:** It iterates through a list of target `.onion` sites. For each site, it sends a GET request to download the page's HTML content.

4.  **Parsing:** The popular `BeautifulSoup` library is used to parse the raw HTML and extract all human-readable text.

5.  **Searching & Logging:** The extracted text is searched for the presence of predefined keywords (case-insensitively). If any matches are found, the details are printed to the console and written to `scraping_results.txt`.

Requirements
------------

-   [Python 3.x](https://www.python.org/downloads/ "null")

-   [Tor Browser](https://www.torproject.org/download/ "null")

Setup & Installation
--------------------

1.  **Install Python:** Ensure Python 3 is installed on your system. During installation on Windows, make sure to check the box that says **"Add Python to PATH"**.

2.  **Install Libraries:** Open your terminal or Command Prompt and install the necessary Python packages:

    ```
    pip install "requests[socks]"
    pip install beautifulsoup4

    ```

Usage Instructions
------------------

Follow these steps carefully to run the scraper.

1.  **Start Tor Browser:** Open the Tor Browser and click **"Connect"**. Wait until it establishes a full connection and the browser window is open. **You must keep the Tor Browser running in the background while the script is active.**

2.  **Check Firewall (Windows Users):** The Tor Browser provides a proxy on port **9150**. On its first run, your firewall (like Windows Defender) may block your Python script from connecting to this proxy. If you encounter connection errors, you may need to create an **Outbound Rule** in your firewall settings to allow your `python.exe` to connect to `127.0.0.1` on TCP port `9150`.

3.  **Run the Script:** Open a terminal or Command Prompt, navigate to the project directory, and run the script:

    ```
    python onion_scraper.py

    ```

4.  **Check Results:** The script will print its progress to the console. All findings will be saved in the `scraping_results.txt` file in the same directory.

Configuration
-------------

You can easily customize the sites and keywords the script searches for by editing the `onion_scraper.py` file directly.

-   **To add more sites**, modify the `sites` list:

    ```
    sites = [
        ("Site Name", "[http://examplenewsite.onion/](http://examplenewsite.onion/)"),
        # ... add more here
    ]

    ```

-   **To add more keywords**, modify the `keywords` list:

    ```
    keywords = [
        'new_keyword', 'another_keyword',
        # ... add more here
    ]

    ```

Pushing to GitHub
-----------------

To get your project on GitHub:

1.  Create a new repository on [GitHub](https://github.com/new "null").

2.  Initialize Git in your project folder and push the code:

    ```
    # Initialize a new git repository
    git init

    # Add the files
    git add onion_scraper.py README.md

    # Commit the files
    git commit -m "Initial commit of onion scraper project"

    # Add your GitHub repository URL
    git remote add origin [https://github.com/YourUsername/YourRepositoryName.git](https://github.com/YourUsername/YourRepositoryName.git)

    # Push the code to GitHub
    git push -u origin master

    ```

Disclaimer
----------

This tool is intended for educational purposes and security research only. Accessing sites on the Tor network carries inherent risks. The stability of `.onion` sites is extremely low; expect many sites to be offline. Please use this script responsibly and ethically.

Made by Adnan