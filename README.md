# Email Shortlist Checker

This project is a Python script that automatically checks your unread Gmail messages for Excel attachments. It scans these attachments for your name and roll number to determine if you have been shortlisted, and applies a corresponding label to the email.

## Setup

1.  **Clone the repository (if on Git):**
    `git clone <your-repo-url>`

2.  **Install dependencies:**
    `pip install -r requirements.txt`

3.  **Configure Gmail API:**
    - Follow the steps in the Google API documentation to enable the Gmail API and download your `credentials.json` file.
    - Place the `credentials.json` file in the `credentials/` directory.

4.  **Update Configuration:**
    - Open `config/config.json` and fill in your details (`name`, `roll_number`), the names of your Gmail labels, and potential column headers for the Excel files.

## Running the Script

To start the checker, run the following command from the root directory:

`python src/main.py`

The first time you run it, you will be prompted to authorize the application through your web browser. After that, your credentials will be stored in `credentials/token.json` for future runs.