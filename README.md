# FastAPI Dockerized

This project is a Dockerized FastAPI application with a clean package structure.

## Project Structure

```
FastAPI/
├── app/
│   ├── main.py
│   ├── routes/
│   │   └── users.py
│   ├── models/
│   │   └── user.py
│   ├── services/
│   │   └── user_service.py
│   └── database/
│       ├── __init__.py
│       └── storage.py
├── tests/
│   └── test_app.py
├── Dockerfile
├── requirements.txt
├── docker-compose.yml
└── README.md
```

## App entrypoint

The application is served from `app/main.py` and includes the user routes from `app/routes/users.py`.

## Build and run

Build the Docker image:
```bash
docker build -t fastapi-app .
```

Run the container:
```bash
docker run -p 8000:8000 fastapi-app
```

Or use Docker Compose:
```bash
docker-compose up --build
```

Then open:
- http://localhost:8000/
- http://localhost:8000/users

## Tests

Install dependencies and run pytest:
```bash
pip install -r requirements.txt
pytest
```
