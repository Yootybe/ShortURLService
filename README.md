# URL Shortener

A simple URL shortener service.

## Installation and Run Without Docker

Make sure Python 3.11+ is installed on your system. Clone the repository and navigate to the project folder. Create a virtual environment:

```bash
python -m venv venv
```

Install the required dependencies:

```bash
pip install fastapi uvicorn sqlalchemy pydantic pytest
```

Run the server:

```bash
uvicorn app.main:app --reload
```

The server will be available at `http://127.0.0.1:8000`. You can open Swagger UI for interactive testing at `http://127.0.0.1:8000/docs`.

## API Usage Examples

### POST /shorten

Create a shortened URL. Send a JSON payload with the original URL:

```bash
curl -X POST "http://127.0.0.1:8000/shorten" -H "accept: application/json" -H "Content-Type: application/json" -d '{"url":"https://google.com"}'
```

Response:

```json
{
  "short_id": "NadcGY"
}
```

### GET /{short_id}

Redirects to the original URL associated with the given short ID:

```bash
Open browser and enter
http://127.0.0.1:8000/NadcGY
```

The server will return an HTTP redirect to `https://google.com`.

### GET /stats/{short_id}

Returns statistics about the shortened URL, including the number of clicks:

```bash
curl -X GET "http://127.0.0.1:8000/stats/NadcGY"
```

Response:

```json
{
  "url": "https://google.com",
  "clicks": 1
}
```

## Run With Docker (Not tested)

Make sure Docker and docker-compose are installed, then run:

```bash
docker-compose up --build
```

The API will be available at `http://localhost:8000`.

## Tests
Use command
```bash
pytest .\tests\test.py
```
to run unit tests