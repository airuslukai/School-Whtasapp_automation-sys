from flask import Flask, render_template, redirect, url_for
from config import Config
from database import init_db, get_user_by_id
from flask_login import LoginManager, login_required

app = Flask(__name__, template_folder='../frontend/templates', static_folder='../frontend/static')
app.config.from_object(Config)

init_db(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'auth.login'

@login_manager.user_loader
def load_user(user_id):
    return get_user_by_id(user_id)

from routes.webhook import webhook_bp
from routes.api import api_bp
from routes.auth import auth_bp

app.register_blueprint(webhook_bp)
app.register_blueprint(api_bp, url_prefix='/api')
app.register_blueprint(auth_bp, url_prefix='/auth')

@app.route('/')
@login_required
def index():
    return render_template('dashboard.html')

@app.route('/principal')
@login_required
def principal():
    return render_template('principal.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
