from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# 初始化資料庫
def init_db():
    conn = sqlite3.connect('memo.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS memos
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  title TEXT NOT NULL,
                  content TEXT NOT NULL)''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = sqlite3.connect('memo.db')
    c = conn.cursor()
    c.execute("SELECT * FROM memos")
    memos = c.fetchall()
    conn.close()
    return render_template('index.html', memos=memos)

@app.route('/add', methods=['GET', 'POST'])
def add_memo():
    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']
        conn = sqlite3.connect('memo.db')
        c = conn.cursor()
        c.execute("INSERT INTO memos (title, content) VALUES (?, ?)", (title, content))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/edit/<int:memo_id>', methods=['GET', 'POST'])
def edit_memo(memo_id):
    conn = sqlite3.connect('memo.db')
    c = conn.cursor()
    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']
        c.execute("UPDATE memos SET title=?, content=? WHERE id=?", (title, content, memo_id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    else:
        c.execute("SELECT * FROM memos WHERE id=?", (memo_id,))
        memo = c.fetchone()
        conn.close()
        return render_template('edit.html', memo=memo)

@app.route('/delete/<int:memo_id>')
def delete_memo(memo_id):
    conn = sqlite3.connect('memo.db')
    c = conn.cursor()
    c.execute("DELETE FROM memos WHERE id=?", (memo_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
