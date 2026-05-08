from flask import Flask, redirect, url_for, session, jsonify
from authlib.integrations.flask_client import OAuth
from flask import Flask, redirect, url_for, session, jsonify, render_template

app = Flask(__name__)
app.secret_key = "SECRET_KEY"

oauth = OAuth(app)

github = oauth.register(
    name='github',
    client_id='Ov23liLx3HLF2f0uJ5LU',
    client_secret='fa430264b1a14cf126303c2f0f6d7e98c6602a9a',
    access_token_url='https://github.com/login/oauth/access_token',
    authorize_url='https://github.com/login/oauth/authorize',
    api_base_url='https://api.github.com/',
    client_kwargs={'scope': 'user:email'},
)

from flask import render_template

@app.route('/')
def home():
    return render_template('login.html')

@app.route('/login')
def login():
    return github.authorize_redirect(url_for('callback', _external=True))

@app.route('/callback')
def callback():
    token = github.authorize_access_token()
    user = github.get('user').json()

    session['user'] = user

    return redirect('/profile')

@app.route('/profile')
def profile():

    if 'user' not in session:
        return "Unauthorized", 401

    return jsonify(session['user'])

@app.route('/logout')
def logout():

    session.pop('user', None)

    return "Logged out successfully"

if __name__ == '__main__':
    app.run(debug=True)