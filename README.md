# Personal Knowledge Assistant

Hi! I'm learning to code and currently know a little Python. I built this project as a hands-on way to practice programming and learn how a small web application works.

The app lets me add, view, search, and delete personal notes. It uses SQLite to store notes, FastAPI for the API, and HTML, CSS, and JavaScript for the web interface.

## Features

- Add, view, search, and delete notes
- Store notes in a local SQLite database
- Use the web interface or command-line app
- Explore the API with FastAPI's interactive documentation

## Run locally on Windows

Create a virtual environment and install the dependencies:

```cmd
py -m venv .venv
.venv\Scripts\activate
py -m pip install -r requirements.txt
```

Start the web app with:

```cmd
py run_web.py
```

Open `http://127.0.0.1:8000` in your browser. The API documentation is at `http://127.0.0.1:8000/docs`.

To run the command-line app instead, use:

```cmd
py main.py
```

## Run with Docker

From the project directory, build and start the app:

```cmd
docker build -t personal-knowledge-assistant .
docker run --name pka-api -p 8000:8000 -v "%cd%\notes.db:/app/notes.db" personal-knowledge-assistant
```

Open `http://127.0.0.1:8000` in your browser. Stop the container with `Ctrl+C`.

## Run tests

```cmd
py -m pytest
```
