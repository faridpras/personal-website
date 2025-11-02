from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/about')
def about():
    data_diri = {
        "nama": "Farid Prasetyo",
        "nim": "21050122120025",
        "jurusan": "Teknik Mesin",
        "universitas": "Universitas Diponegoro"
    }
    return render_template('about.html', data=data_diri)

@app.route('/contact')
def contact():
    kontak = {
        "email": "faridprasetyo@example.com",
        "instagram": "@faridprasetyo",
        "telepon": "+62 812 3456 7890"
    }
    return render_template('contact.html', kontak=kontak)

if __name__ == '__main__':
    app.run(debug=True)
