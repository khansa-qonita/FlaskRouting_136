from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    nama = request.form['nama']
    nim = request.form['nim']
    kelas = request.form['kelas']

    return f"""
    <h1>Data Mahasiswa</h1>
    <p>Nama : {nama}</p>
    <p>NIM : {nim}</p>
    <p>Kelas : {kelas}</p>

    """

if __name__ == '__main__':
    app.run(debug=True)
    