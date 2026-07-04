import os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "yellowpos-dev-key")

    SQLALCHEMY_DATABASE_URI = ("postgresql://postgres:admin123@localhost:5432/yellowpos")

    SQLALCHEMY_TRACK_MODIFICATIONS = False
