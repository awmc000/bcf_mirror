from flask import Flask

app = Flask(__name__)

routes = [
    ('DUK', 'TSA'),
    ('TSA', 'DUK'),
    ('NAN', 'HSB'),
    ('HSB', 'NAN')
]

@app.route("/")
def homepage():
    def generate_rows():
        rows = ''
        for a, b in routes:
            rows += f'''
                <tr>
                    <td><a href="/{a}/{b}">{a}-{b}</a></td>
                    <td><a href="/{b}/{a}">{b}-{a}</a></td>
                </tr>
            '''
        return rows
    return f'''
    <h1>BCF Mirror</h1>
    <table>
        {generate_rows()}
    </table>
    '''

@app.route("/<origin>/<dest>")
def timetable(origin, dest):
    return f'''
        todo: {origin} -> {dest} timetable
        <a href="/">go back</a>
    '''

