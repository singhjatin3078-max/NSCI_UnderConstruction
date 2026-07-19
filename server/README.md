# AI Commercial Loan Underwriting System Backend

This is the backend service architecture for the AI Commercial Loan Underwriting System, built with FastAPI.

## Project Structure
- `app/api/v1/`: Endpoint routing handlers grouped by domains (auth, customer, bank, admin, application, documents).
- `app/core/`: Main startup configuration and settings.
- `app/config/`: Configuration loaders.
- `app/database/`: Database connection initializers.
- `app/models/`: Database models.
- `app/schemas/`: Pydantic schemas for request/response validation.
- `app/services/`: Core business logic service layer.
- `app/repositories/`: Data access layer abstraction.
- `app/middleware/`: Custom HTTP request/response middleware.
- `app/dependencies/`: FastAPI dependency injections.
- `app/constants/`: System constants.
- `app/utils/`: Helper utility libraries.

## Environment Variables
Before running the project, copy the environment variable template and set the required variables:
```bash
cp .env.example .env
```
Fill in the values inside `.env` to customize your system settings, databases, or API keys.

## Database Setup
MongoDB Atlas configuration will be completed in the next phase. Connection strings and Atlas driver setup details will be integrated directly with the database layer handlers.

## Getting Started
1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Or venv\Scripts\activate on Windows
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   uvicorn app.main:app --reload
   ```
