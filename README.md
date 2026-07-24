# MatchDay Tracker & Prediction App
## Overview
This is a web app where soccer fans can log in, view upcoming real-world fixtures, see team stats, and submit score predictions. If their prediction is correct, they earn points and climb a global user leaderboard. This project perfectly balances the presentation of a complete application with heavy behind-the-scenes logic.
## Technical Architecture

|**Component**|**Technology**|**Purpose**|
|---|---|---|
|**Backend Framework**|Django|Handles routing, database ORM, and templating.|
|**Database**|SQLite & PostgreSQL|Uses SQLite for development, migrating to PostgreSQL for production.|
|**Frontend**|HTML/CSS & Bootstrap|Builds the user interface and utilizes Bootstrap for quick, clean styling.|
|**External Data**|REST API|Pulls real fixture data from APIs like football-data.org or API-Sports.|

## Core Features (MVP)
- **User Accounts:** This feature manages secure login, registration, and profile management. It fundamentally demonstrates skills in security and session management.
- **Live Fixture Feed:** The application fetches upcoming matches and past results from an external source. A background script or view utility utilizes the `requests` library to fetch these soccer matches and save them to the database. This highlights practical API integration.
- **Prediction Engine:** This system lets users submit and update their score predictions via web forms. It serves to showcase database management and CRUD operations.
- **Global Leaderboard:** This component ranks users based on accurate predictions. The backend logic compares the actual match result from the API against the user's prediction and awards points accordingly. This demonstrates complex Django ORM query optimization and logic.
## Database Schema (Preliminary)
The database structure is mapped out to dictate how the primary models interact with each other.
- **User Model:** Manages accounts using Django's built-in auth.
- **Match Model:** Stores the real-world fixture data retrieved from the external REST API.
- **Prediction Model:** Links a specific User to a specific Match along with their submitted score.
## Engineering Practices
- **Code Quality & Environment:** The project is isolated in a clean virtual environment, tracked via Git version control, and written adhering to PEP 8 readable code standards.
- **Testing:** Comprehensive unit tests are written for the prediction scoring logic and API fetching functions. These tests are built using `pytest` or `unittest`.
- **Deployment:** The application will be deployed to a cloud platform like Render, Heroku, or PythonAnywhere. This ensures that recruiters can actually click a link and interact with the functional software.
## Local Setup Instructions
_(To be populated with exact virtual environment, dependency installation, and environment variable instructions once development begins)._