from flask import Flask, render_template, redirect, url_for
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('coffee.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS coffees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            votes INTEGER DEFAULT 0
        )
    ''')

    count = conn.execute('SELECT COUNT(*) FROM coffees').fetchone()[0]

    if count == 0:
        coffees = [
            ('Espresso', 0),
            ('Cappuccino', 0),
            ('Latte', 0),
            ('Mocha', 0),
            ('Cold Coffee', 0)
        ]
        conn.executemany(
            'INSERT INTO coffees (name, votes) VALUES (?, ?)',
            coffees
        )

    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = get_db_connection()
    coffees = conn.execute('SELECT * FROM coffees').fetchall()
    conn.close()
    return render_template('index.html', coffees=coffees)

@app.route('/vote/<int:id>')
def vote(id):
    conn = get_db_connection()
    conn.execute(
        'UPDATE coffees SET votes = votes + 1 WHERE id=?',
        (id,)
    )
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)