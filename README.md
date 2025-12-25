# Instagram Follower Bot (Selenium)

A Python automation script built using Selenium WebDriver that logs into Instagram, opens the followers list of a target account, scrolls through it, and follows users with small, human-like delays.

This project was built as a learning exercise to better understand Selenium and browser automation. It is not intended to be a production-ready bot.

---

## Disclaimer

This project is for educational purposes only.

Automating Instagram goes against Instagram’s Terms of Service. Running this script too aggressively or too frequently can lead to action blocks or permanent account bans.

Use this only on test or throwaway accounts, and at your own risk.

---

## Features

* Logs into Instagram using environment variables
* Handles cookie prompts, login dialogs, and notification popups
* Opens the followers list by mimicking real user interactions
* Scrolls the followers modal on a dynamic, React-based UI
* Avoids common stale element reference issues
* Uses randomized delays to reduce obvious bot-like behavior
* Organized using a clean, class-based structure

---

## What This Project Demonstrates

* Selenium WebDriver fundamentals
* Proper use of explicit waits instead of relying on fixed sleeps
* Handling dynamic DOM updates on modern web apps
* Avoiding StaleElementReferenceException in scrolling views
* Safely interacting with modals and infinite-scroll lists
* Basic automation hygiene such as environment variables and timing controls

---

## Requirements

* Python 3.9 or higher
* Google Chrome
* ChromeDriver (matching your installed Chrome version)

### Python Dependencies

```bash
pip install selenium python-dotenv
```

---

## Environment Variables

Create a `.env` file in the project root directory:

```env
INSTAUSERNAME=your_instagram_username
INSTAPASSWORD=your_instagram_password
ACCOUNT=target_account_username
```

Do not hardcode credentials in the source code, and never commit your `.env` file to GitHub.

---

## How to Run

```bash
python main.py
```

When executed, the script will:

1. Open Instagram
2. Log into the account
3. Navigate to the target profile
4. Open the followers modal
5. Scroll through the followers list
6. Follow the visible users

---

## Customization

### Change the number of scrolls

```python
bot.find_followers(scrolls=15)
```

### Adjust follow delay

```python
time.sleep(random.uniform(2.5, 5.5))
```

Increasing delays lowers the risk of triggering Instagram’s rate limits.

---

## Limitations

* No built-in protection against action blocks
* Does not handle private accounts
* No maximum follow limit per run
* UI changes on Instagram may break selectors
* Selenium-based automation is easy for Instagram to detect

This script is not a stealth solution.

---

## Future Improvements

* Add a maximum follow limit per session
* Implement retry and cooldown logic
* Detect button states (Follow / Following / Requested)
* Add proper logging instead of print statements
* Experiment with headless and stealth configurations

---

## Author Notes

This project exists to help me learn Selenium properly, including the parts that tend to break when dealing with real world websites.

If something stops working, that’s part of the learning
