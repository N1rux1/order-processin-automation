from flask import Flask

app = Flask(__name__)

@app.route("/")
def show_mock():
    return("Mock ERP funcionando")

@app.route("/hola")
def greet():
    return "Hallooo"

if __name__ == "__main__":
    app.run(debug=True)
