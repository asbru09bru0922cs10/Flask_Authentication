from flask import Flask
from config import config
from models import mysql
from routes import auth

app = Flask(__name__)
app.config.from_object(config)


mysql.init_app(app)


app.register_blueprint(auth)


if __name__ == '__main__':
    app.run(debug=True)