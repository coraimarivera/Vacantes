#!/bin/bash

# Instalar dependencias (opcional si ya están instaladas)
pip install -r requirements.txt

# Levantar la API con FastAPI
uvicorn app:app --host 0.0.0.0 --port 8000
