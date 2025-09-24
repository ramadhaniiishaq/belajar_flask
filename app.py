from flask import Flask,render_template


app = Flask (__name__)
@app.route('/gambar')
def gambar():
    return 'halooo'

@app.route ('/')
def index():
    return render_template("index.html",title ="arigatuoo")


@app.route ('/bann')
def bann():
    return "barang kali"

if __name__ == '__main__':
    app.run(debug=True)