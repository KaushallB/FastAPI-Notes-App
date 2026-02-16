# FastAPI Notes App

A simple Notes web app built with FastAPI, MongoDB (PyMongo), and Jinja2 templates. It lets you create notes with a title, description, and optional "important" flag, then lists them on the homepage.

## Features

- Create notes via a web form
- Mark notes as important
- View all notes on the homepage
- Server-rendered UI with Jinja2

## Tech Stack

- FastAPI
- Jinja2 templates
- MongoDB (PyMongo)
- Bootstrap 5

## Project Structure

```
.
├── main.py
├── requirements.txt
├── config/
│   └── db.py
├── models/
│   └── note.py
├── routes/
│   └── note.py
├── schemas/
│   └── note.py
├── static/
│   └── styles.css
└── templates/
    └── index.html
```

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```
pip install -r requirements.txt
```

3. Create a `.env` file in the project root:

```
MONGO_URI=your_mongodb_connection_string
```

## MongoDB Atlas (Create Your Own Cluster)

1. Go to https://www.mongodb.com/atlas and sign in or create an account.
2. Create a new project, then create a free tier cluster.
3. Add a database user (username and password).
4. Allow your IP address in Network Access (or use `0.0.0.0/0` for local testing).
5. Click "Connect" and copy the connection string.
6. Paste the connection string into your `.env` file as `MONGO_URI`.

## Run the App

```
uvicorn index:app --reload
```

Then open:

```
http://127.0.0.1:8000/
```

