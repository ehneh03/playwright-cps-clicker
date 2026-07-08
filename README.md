# Playwright CPS Clicker

This is a small browser automation project built with Playwright.

I first came across the idea of UI layer automation through tools like Playwright and Selenium. Instead of only reading about them, I wanted to create a simple use case that would let me understand how browser automation works in practice.

The use case: competing against my girlfriend’s younger brother on a clicks-per-second website, while he uses an autoclicker mouse.

This project opens a browser, navigates to a CPS test website, finds the clickable area, and repeatedly clicks it for a fixed duration.

## What This Project Does

* Opens a Chromium browser using Playwright
* Navigates to `https://cpstest.org/`
* Locates the clickable area on the page
* Calculates the center position of the clickable area
* Repeatedly clicks that position for a fixed number of seconds
* Prints the total number of clicks and calculated CPS

## Tech Stack

* Python
* Playwright
* Chromium

## Project Structure

```text
playwright-cps-clicker/
├── cps_clicker.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the required Python packages:

```bash
pip install -r requirements.txt
```

Install the Playwright browser:

```bash
playwright install chromium
```

## Running the Script

Run:

```bash
python cps_clicker.py
```

The browser will open, go to the CPS website, and click the target area repeatedly for the configured duration.

## Configuration

You can change the click duration in `cps_clicker.py`:

```python
DURATION_SECONDS = 5
```

For example, to click for 10 seconds:

```python
DURATION_SECONDS = 10
```

## Key Learning Points

Through this project, I learned how to:

* Launch a browser using Playwright
* Navigate to a webpage
* Use locators to find elements
* Retrieve an element’s bounding box
* Click at specific page coordinates
* Use Python timing logic to control automation duration
* Structure a simple automation project for GitHub

## Notes

This project is meant for learning browser automation on a harmless test website. It should not be used to spam, abuse, or automate interactions on real websites where automation is not allowed.
