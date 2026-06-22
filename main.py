from fastapi import FastAPI

from routes.user_routes import router as user_router
from routes.employee_routes import router as employee_router
from routes.product_routes import router as product_router
from routes.customer_routes import router as customer_router

app = FastAPI(title="FAST API")

app.include_router(user_router)
app.include_router(employee_router)
app.include_router(product_router)
app.include_router(customer_router)
