# Quote Generator API (Quote-API)

A minimal Flask app that returns random motivational quotes.

## Run locally (without Docker)
```bash
python -m venv venv
source venv/bin/activate    # on Windows use: venv\Scripts\activate
pip install -r app/requirements.txt
python app/app.py
# open http://localhost:8080/quote
```

## Run with Docker
```bash
docker build -t quote-api .
docker run -p 8080:8080 quote-api
# open http://localhost:8080/quote
```

## Run with Docker Compose
```bash
docker compose up --build
```

## GitHub Actions
The included workflow `.github/workflows/ci.yml` builds and pushes the Docker image to Docker Hub on push to `main`.
Replace `yourdockerhubusername` and add `DOCKERHUB_USERNAME` / `DOCKERHUB_TOKEN` secrets in your repo settings.
