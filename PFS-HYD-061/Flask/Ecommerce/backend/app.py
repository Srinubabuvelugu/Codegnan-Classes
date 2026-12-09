from flask import Flask

from database import createTables




app = Flask(__name__)

@app.route('/')
def home():
    return "Ecommerce API is running"


if __name__ == '__main__':
    print(createTables())
    app.run(debug=True)