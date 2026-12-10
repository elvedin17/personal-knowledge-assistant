Personal Knowledge Assistant

A small full-stack notes app built to practice backend development. It combines a FastAPI REST API, a SQLite database, a vanilla HTML/CSS/JavaScript frontend, automated tests with pytest, and Docker deployment.

Screenshot of the Personal Knowledge Assistant web interface

Features
Add, view, search, and delete notes
Notes are stored in a local SQLite database
Web interface and a command-line version
REST API with interactive documentation (FastAPI / Swagger UI)
Automated tests with pytest
Runs locally or in a Docker container
Tech Stack
Area	Technology
Language	Python 3.10+
API	FastAPI
Database	SQLite
Frontend	HTML, CSS, JavaScript
Testing	pytest
Deployment	Docker
Project Structure
.
├── main.py            # Command-line version of the app
├── run_web.py         # Starts the web app and API
├── requirements.txt   # Python dependencies
├── Dockerfile         # Container image definition
├── docs/              # Screenshots for this README
└── tests/             # pytest tests
Run Locally
Windows
py -m venv .venv
.venv\Scripts\activate
py -m pip install -r requirements.txt
Linux / macOS
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
Start the web app
py run_web.py

On Linux/macOS use python3 run_web.py.

Then open:

Web interface: http://127.0.0.1:8000
API documentation: http://127.0.0.1:8000/docs
Start the command-line version
py main.py
Run with Docker

Build the image:

docker build -t personal-knowledge-assistant .

Create an empty database file first (Windows CMD). This makes sure Docker mounts a file, not a folder:

type nul >> notes.db

Start the container (Windows CMD):

docker run --rm --name pka-api -p 8000:8000 -v "%cd%\notes.db:/app/notes.db" personal-knowledge-assistant

Other shells:

PowerShell: replace %cd% with ${PWD}
Linux / macOS: run touch notes.db first and replace %cd%\notes.db with $(pwd)/notes.db

Open http://127.0.0.1:8000 in your browser. Stop the container with Ctrl+C; --rm removes it automatically, and your notes stay in notes.db.

Run Tests
py -m pytest
What I Learned
Structuring a Python project into small, testable functions
Using SQL with parameterized queries to avoid SQL injection
Building a REST API with FastAPI and connecting it to a frontend
Writing automated tests with pytest
Packaging an app with Docker
Future Improvements
AI-generated note summaries through a language model API (local with Ollama or a hosted API)
Soft delete, so deleted notes can be restored and survive a restart
Tags and categories for notes
