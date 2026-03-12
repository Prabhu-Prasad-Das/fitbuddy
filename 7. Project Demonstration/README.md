# FitBuddy - AI Fitness Plan Generator

An AI-powered workout plan generator using Google's Gemini models (Pro & Flash) with FastAPI backend.

## Features

- Personalized 7-day workout plans based on user goals and intensity
- AI-generated nutrition tips using Gemini Flash
- Feedback-based plan updates using Gemini Pro
- Admin dashboard to view all users and their plans
- Clean, minimal, and responsive UI

## Setup

1. Create a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
- Copy `.env.example` to `.env`
- Add your Groq API key (get it from https://console.groq.com)

4. Run the application:
```bash
uvicorn app.main:app --reload
```

5. Access the app:
- Homepage: http://127.0.0.1:8000
- API Docs: http://127.0.0.1:8000/docs
- Admin Panel: http://127.0.0.1:8000/view-all-users

## Project Structure

```
fitbuddy/
├── app/
│   ├── __init__.py
│   ├── main.py                    # FastAPI app entry point
│   ├── routes.py                  # API routes
│   ├── database.py                # SQLAlchemy models & DB functions
│   ├── gemini_generator.py        # Workout plan generation (Gemini Pro)
│   ├── gemini_flash_generator.py  # Nutrition tips (Gemini Flash)
│   └── updated_plan.py            # Feedback-based plan updates
├── templates/
│   ├── index.html                 # User input form
│   ├── result.html                # Workout plan display
│   └── all_users.html             # Admin dashboard
├── requirements.txt
├── .env.example
└── README.md
```

## Usage

1. Fill in your details on the homepage
2. Select your fitness goal and workout intensity
3. Click "Generate My Plan" to get your personalized workout
4. Submit feedback to update your plan
5. Admins can view all users at `/view-all-users`

## Technologies

- FastAPI - Backend framework
- SQLAlchemy - Database ORM
- SQLite - Database
- Jinja2 - Template engine
- Google Gemini Pro - Workout plan generation
- Google Gemini Flash - Nutrition tips
