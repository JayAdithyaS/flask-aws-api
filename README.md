# flask-aws-api
# Production Python Flask REST API on AWS EC2

A RESTful Task Management API built with Python Flask, validated with automated unit tests, and deployed on an AWS EC2 Ubuntu server using Gunicorn, `systemd`, and an Nginx reverse proxy.

## Architecture
`Client (HTTP Port 80) ➔ Nginx Reverse Proxy ➔ Gunicorn WSGI (127.0.0.1:5000) ➔ Flask REST API`

## Tech Stack
- **Backend:** Python 3, Flask
- **WSGI & Process Management:** Gunicorn, Linux `systemd`
- **Web Server / Reverse Proxy:** Nginx
- **Cloud Infrastructure:** AWS EC2 (Ubuntu), VPC Security Groups
- **Testing:** Python `unittest`

## API Endpoints
| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Health check returning API status |
| `GET` | `/api/tasks` | Retrieve all tasks in JSON format |
| `POST` | `/api/tasks` | Create a new task (`{"title": "Task name"}`) |

## Local Setup & Unit Testing
```bash
git clone [https://github.com/YOUR-USERNAME/flask-aws-api.git](https://github.com/YOUR-USERNAME/flask-aws-api.git)
cd flask-aws-api
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m unittest test_app.py -v
