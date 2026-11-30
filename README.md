# Web Automation using Selenium

A Python-based web automation project built using **Selenium WebDriver**. This project automates browser interactions on the DemoQA website, including login, form filling, and file downloading.

## Features

- **Automated Login:** Opens the DemoQA login page and enters user credentials.
- **Form Automation:** Navigates to the Text Box section, fills in user details, and submits the form.
- **File Download:** Navigates to the Upload and Download section and automatically downloads a sample file.
- **Explicit Waits:** Uses `WebDriverWait` and expected conditions to wait for web elements before interacting with them.
- **Chrome Configuration:** Configures Chrome preferences to save downloaded files in the working directory.

## Technologies Used

- Python
- Selenium WebDriver
- Google Chrome
- ChromeDriver

## Project Structure

```text
project13-web_automation-selenium/
│
├── chromedriver-mac-arm64/
│   └── chromedriver
│
├── main.py
├── example.py 
├── .gitignore
└── README.md
```

## Prerequisites

- Python 3.10 or later
- Google Chrome
- Selenium
- Compatible ChromeDriver (if using the manually configured driver)

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/anjalichauhan33445/web-automation-selenium.git
```

### 2. Navigate to the project directory

```bash
cd project13-web_automation-selenium
```

### 3. Install dependencies

```bash
pip install selenium
```

**4. Configure ChromeDriver

Download a ChromeDriver compatible with your installed Google Chrome version and your system architecture.

Update the driver path if necessary.

### 5. Run the project

```bash
python main.py
```

## How It Works

The project uses a `WebAutomation` class containing four main methods:

| Method | Description |
| --- | --- |
| `__init__()` | Configures Chrome options, download preferences, and WebDriver. |
| `login()` | Opens DemoQA's login page and enters credentials. |
| `fill_form()` | Navigates to the Text Box page, fills in details, and submits the form. |
| `download()` | Opens the Upload and Download page and downloads a file. |
| `close()` | Closes the browser session. |

## Website Used

[DemoQA – Practice Automation Website](https://demoqa.com/)

## Learning Outcomes

Through this project, I practised:

- Browser automation using Selenium.
- Locating web elements using XPath and ID.
- Interacting with input fields and buttons.
- Handling dynamic elements using explicit waits.
- Configuring Chrome WebDriver and download preferences.
- Automating repetitive browser tasks using Python.

---

**Note:** This is a practice project created for learning Selenium and browser automation. The website and its elements may change over time, which can require updates to the automation code.