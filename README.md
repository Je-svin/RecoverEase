# RecoverEase – Instagram Account Recovery Guidance Platform

## Overview
RecoverEase is a multilingual web application designed to guide non-technical users through the official recovery process for hacked Instagram accounts.

The application identifies account-related problems through a questionnaire and provides personalized, step-by-step recovery guidance.

## Features
- Multilingual interface: English, Malayalam, Hindi and Tamil.
- Interactive recovery questionnaire.
- Eight Instagram account problem categories.
- Personalized recovery recommendations.
- Official Instagram account recovery resources.
- SQLite database for questionnaire responses.
- Password-protected administrator dashboard.
- Response analytics and CSV export.

## Technologies Used
- Python
- Streamlit
- SQLite
- Pandas
- HTML and CSS

## Project Structure
- `app.py` – Main application.
- `admin.py` – Administrator dashboard.
- `modules/` – Questionnaire, recovery guidance and language modules.
- `database/` – Database operations.
- `data/` – Recovery and translation data.

## Installation

1. Clone the repository:
   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Navigate into the project:
   ```bash
   cd RecoverEase
   ```

3. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

4. Activate it on Windows:
   ```powershell
   .\venv\Scripts\activate
   ```

5. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```

6. Run the application:
   ```bash
   streamlit run app.py
   ```

## Security Notice
RecoverEase does not access Instagram accounts or perform account recovery itself. Users are directed to Instagram's official recovery process. Never share passwords, OTPs or recovery codes.

## Disclaimer
RecoverEase is an independent educational guidance project and is not affiliated with or endorsed by Instagram or Meta.
