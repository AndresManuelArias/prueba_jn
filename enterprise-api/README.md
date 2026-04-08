# Enterprise API

A FastAPI-based REST API for managing enterprises and their codes.

## Features

- CRUD operations for Enterprises
- CRUD operations for Codes (associated with Enterprises)
- PostgreSQL database with SQLAlchemy ORM
- Pydantic schemas for validation
- Swagger documentation at `/docs`

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up PostgreSQL database (or use Docker Compose):
   ```bash
   docker-compose up -d db
   ```

3. Run the application:
   ```bash
   uvicorn app.main:app --reload
   ```

4. Access the API at `http://localhost:8000`
5. Swagger docs at `http://localhost:8000/docs`

## API Endpoints

### Enterprises
- `GET /api/v1/enterprises/` - List all enterprises
- `GET /api/v1/enterprises/{id}` - Get enterprise by ID
- `POST /api/v1/enterprises/` - Create new enterprise
- `PUT /api/v1/enterprises/{id}` - Update enterprise
- `DELETE /api/v1/enterprises/{id}` - Delete enterprise

### Codes
- `GET /api/v1/codes/` - List all codes
- `GET /api/v1/codes/{id}` - Get code by ID
- `GET /api/v1/enterprises/{id}/codes` - Get codes for enterprise
- `POST /api/v1/codes/` - Create new code
- `PUT /api/v1/codes/{id}` - Update code
- `DELETE /api/v1/codes/{id}` - Delete code

## Testing

Run tests with:
```bash
pytest
```