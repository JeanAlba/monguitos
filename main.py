from fastapi import FastAPI
import uvicorn
from controllers import router

app = FastAPI(
    title="Monguitos API - Catálogo de Produtos",
    description="API RESTful desenvolvida com FastAPI e MongoDB (PyMongo) para CRUD e buscas avançadas com operadores nativos.",
    version="1.0.0"
)

app.include_router(router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
