
# Database configuration for Flask application using MySQL
from flask import Flask
import os
from dotenv import load_dotenv

load_dotenv()

DB_USER = os.getenv('DB_User')
DB_PASSWORD = os.getenv('DB_Password')
DB_HOST = os.getenv('DB_Host')
DB_NAME = os.getenv('DB_Name')

# Correctly formatted string using f-string
SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"
SQLALCHEMY_TRACK_MODIFICATIONS = False

print("✅ Database URI set successfully")

