from flask import Flask, render_template, request, session,redirect, url_for
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from models import db, User

app = Flask(__name__)
app.secret_key = '6ba6d6a7e727fb2ec4f6a641312c15885647981a874e4c9650841a3dee5c5777'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///parking.db'
db.init_app(app)

@app.route('/register', methods = ['POST', 'GET'])
def register():
    if(request.method == 'POST'):
        username = request.form.get('username')
        password = request.form.get('password')

        user = User(username = username, password=password)
        user_details = User.query.filter_by(username).first()
        if user_details:
            error = 'Username already exists'
            return render_template('login.html', error=error)
        else:
            db.session.add(user)
            db.session.commit()
            return redirect(url_for('login'))
    return render_template('register.html')

if __name__ == "__main__":
    app.run(debug=True)
