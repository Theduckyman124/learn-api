# FastAPI Enterprise Template

A production-ready FastAPI application template with Docker support.

## Features

- Modern FastAPI application structure
- Docker and Docker Compose configuration
- Environment-based settings
- CORS middleware
- Comprehensive error handling
- Service layer architecture$$
- Testing setup with pytest
- Code formatting and linting (Black, isort, Flake8)
- Type checking with mypy
- CI/CD ready

## Project Structure

```
.
├── app
│   ├── api
│   │   ├── api.py
│   │   └── endpoints
│   │       └── items.py
│   ├── core
│   │   ├── config.py
│   │   ├── exceptions.py
│   │   └── service.py
│   ├── models
│   ├── schemas
│   │   └── item.py
│   ├── services
│   │   └── item.py
│   ├── main.py
│   └── requirements.txt
├── tests
│   └── test_api.py
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── .flake8
└── README.md
```

## Requirements

- Docker and Docker Compose
- Python 3.9+
- Poetry (optional, for development)

## Getting Started

### Using Docker

1. Build and run with Docker Compose:
```bash
docker-compose up --build
```

2. Access the API at `http://localhost:8000`
   - API documentation: `http://localhost:8000/docs`
   - OpenAPI schema: `http://localhost:8000/openapi.json`

### Local Development

1. Create a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
```

2. Install dependencies:
```bash
pip install -r app/requirements.txt
```

3. Run the application:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## API Endpoints

- `GET /api/v1/health`: Health check endpoint
- `GET /api/v1/items`: List all items
- `POST /api/v1/items`: Create a new item
- `GET /api/v1/items/{id}`: Get item by ID
- `PUT /api/v1/items/{id}`: Update an item
- `DELETE /api/v1/items/{id}`: Delete an item

## Development Tools

- **Testing**: `pytest tests/`
- **Format Code**: `black app/ tests/`
- **Sort Imports**: `isort app/ tests/`
- **Lint Code**: `flake8 app/ tests/`
- **Type Check**: `mypy app/`

## Environment Variables

Create a `.env` file in the root directory:

```env
APP_NAME="FastAPI Template"
DEBUG=True
VERSION="1.0.0"
API_PREFIX="/api/v1"
```

## Contributing

1. Format your code: `black . && isort .`
2. Run tests: `pytest`
3. Check types: `mypy app/`