from flask import Flask, render_template, request, redirect, url_for, session
from flask_mysqldb import MySQL

app = Flask(__name__)

app.secret_key = '!@#$'

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'flaskmysql'
mysql = MySQL(app)

@app.route('/')
def index():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST' and 'inpEmail' in request.form and 'inpPass' in request.form:
        email = request.form['inpEmail']
        password = request.form['inpPass']
        
        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM users WHERE email = %s and password = %s", (email, password))
        user = cur.fetchone()
        cur.close()

        if user:
            session['is_logged_in'] = True
            session['username'] = user[1]
            return redirect(url_for('home'))
        else:
            return render_template('login.html')
    
    return render_template('login.html')

@app.route('/home')
def home():
    if 'is_logged_in' in session:
        cursor = mysql.connection.cursor()
        cursor.execute("SELECT * FROM users")
        data = cursor.fetchall()
        cursor.close()
        
        return render_template('home.html', users=data)
    else:
        return redirect(url_for('login'))

@app.route('/logout')
def logout():
    session.pop('is_logged_in', None)
    session.pop('username', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
