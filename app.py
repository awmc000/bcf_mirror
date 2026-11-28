from flask import Flask

app = Flask(__name__)

@app.route("/")
def homepage():
    return '''
    <h1>BCF Mirror</h1>
    <table>
        <tr>
            <td><a href="#">DUK-TSA</a></td>
            <td><a href="#">TSA-DUK</a></td>
        </tr>
        <tr>
            <td><a href="#">NAN-HSB</a></td>
            <td><a href="#">HSB-NAN</a></td>
        </tr>
    </table>
    '''

@app.route("/<origin>/<dest>")
def timetable(origin, dest):
    return f"todo: {origin} -> {dest} timetable"

