import os

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-insecure-secret")  # week1: insecure default
    DB_PATH = os.getenv("DB_PATH", "/data/app.db")
    DEBUG = os.getenv("DEBUG", "1") == "1"

class DevConfig(Config):
    DEBUG = True