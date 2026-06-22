# Insurance Border API

A FastAPI application with routes for managing users, employees, customers, and products.

## Project Structure

```text
fastapi-user-api/
├── models/             # Pydantic schemas/models
│   ├── user.py
│   ├── customer.py
│   ├── employee.py
│   └── product.py
├── routes/             # API routes
│   ├── user_routes.py
│   ├── customer_routes.py
│   ├── employee_routes.py
│   └── product_routes.py
├── database.py         # SQLAlchemy connection layer (PostgreSQL/MySQL/SQLite)
├── main.py             # Entry point of the FastAPI application
├── requirements.txt    # Project dependencies
├── render.yaml         # Render blueprint for deployment
├── .env.example        # Environment variables template
└── .gitignore          # Git ignore file
```

## Setup & Running Locally

1. **Clone the repository** (if not already done).
2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # On Windows: .\venv\Scripts\activate
   ```
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Configure environment variables**:
   Copy `.env.example` to `.env` and fill in your connection details (e.g., MySQL or PostgreSQL).
5. **Run the server**:
   ```bash
   uvicorn main:app --reload
   ```
   The API will be available at `http://127.0.0.1:8000`. You can access the auto-generated documentation at `http://127.0.0.1:8000/docs`.
