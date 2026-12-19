from flask import Flask
from database import create_database
app=Flask(__name__)

create_database() 
@app.route('/')

def home():
    return "welcome to sunrise library management system"

if __name__ == "__main__":
    app.run(debug=True)
    