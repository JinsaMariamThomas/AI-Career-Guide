# AI Career Guide 

## Overview

AI Career Guide is a Flask-based web application that helps students explore career paths using Google Gemini AI. Students can enter their name, access a personalized dashboard, and chat with an AI career mentor for guidance.

---

## Features

* Student login page
* AI-powered career guidance
* Career dashboard
* AI readiness indicator
* Learning streak tracker
* Voice playback of AI responses
* Modern user interface

---

## Technologies Used

* Python
* Flask
* HTML
* CSS
* Google Gemini API

---

## Project Structure

AI_Student_Guide/

├── app.py

├── README.md

├── .gitignore

├── static/

│ ├── style.css

│ ├── dashboard.css

│ └── images/

├── templates/

│ ├── login.html

│ └── dashboard.html

---

## Installation

### Clone Repository

git clone <repository-url>

### Open Project Folder

cd AI_Student_Guide

### Create Virtual Environment

python -m venv venv

### Activate Virtual Environment

Windows:

venv\Scripts\activate

### Install Dependencies

pip install flask google-genai

### Run Application

python app.py

### Open Browser

http://127.0.0.1:5000

---

## How To Use

1. Launch the application.
2. Enter your name on the login screen.
3. Click Continue.
4. Access the AI Career Dashboard.
5. Ask career-related questions.
6. Receive AI-generated guidance.
7. Use the speaker button to hear responses.

---

## Common Errors and Solutions

### Error: ModuleNotFoundError

Cause:
Required packages are not installed.

Solution:

pip install flask google-genai

---

### Error: Gemini API Authentication Failed

Cause:
Invalid or expired API key.

Solution:
Use a valid Gemini API key and configure it correctly.

---

### Error: Page Not Found (404)

Cause:
Incorrect URL or Flask route.

Solution:
Open:

http://127.0.0.1:5000

---

### Error: Static Files Not Loading

Cause:
Incorrect file paths.

Solution:
Verify CSS, images, and static folder locations.

---

### Error: AI Not Responding

Cause:
Internet connection issue or Gemini API problem.

Solution:
Check internet connection and API configuration.

---

## Current Limitations

* Chat history is stored temporarily in memory.
* User sessions are not stored in a database.
* Dashboard statistics are static.
* Multiple users share the same chat list.

---

## Future Improvements

* User authentication
* Database integration
* Personalized career recommendations
* Resume analysis
* Learning roadmap generation
* Career skill assessment



AI Career Guide Project – 2026
