import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def get_db_connection():
    db = mysql.connector.connect(
        host=os.getenv('DB_HOST'),
        user=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD'),
        database=os.getenv('DB_NAME')
    )

    return db

def create_table():
    db=get_db_connection()
    cursor=db.cursor()

    query="""
    CREATE TABLE IF NOT EXISTS tasks (
    id INT  AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    completed BOOLEAN DEFAULT FALSE
    )"""

    cursor.execute(query)
    db.commit()

    cursor.close()
    db.close()
    
