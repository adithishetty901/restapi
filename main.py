from flask import Flask
from flask_migrate import Migrate

from extensions import db

from API.login import auth_bp
from API.employee import employee_bp

app = Flask(__name__)
# Migration -- applied 
app.config['SQLALCHEMY_DATABASE_URI'] = "mysql+pymysql://root:Adit%401234@localhost:3306/jaya"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

migrate = Migrate(app, db)

app.register_blueprint(auth_bp)
app.register_blueprint(employee_bp)

if __name__ == "__main__":
    app.run(debug=True)
