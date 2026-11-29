"""
app.py

entry point to BC Ferries mirror app
"""
import requests
import json
from flask import Flask

app = Flask(__name__)

routes = []

sched = json.loads(requests.get("https://bcferriesapi.ca/v2/capacity").content)['routes']
for i in range(len(sched)):
    origin = sched[i]['routeCode'][0:3]
    dest = sched[i]['routeCode'][3:]
    routes.append((origin, dest))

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
    def generate_rows():
        route_code = origin + dest
        route = []
        for r in sched:
            if r['routeCode'] == route_code:
                route = r
                cams = route['terminal']['webcams']
                pics = '<br>'.join(['<img src="' + c['imageURL'] + '"/>' for c in cams])
                break
        data_rows = []
        for sailing in route['sailings']:
            row = f'''<tr><td>{sailing['serviceDate']}</td><td>{sailing['scheduledTime']}</td></tr>'''
            data_rows.append(row)
        return '\n'.join(data_rows), pics
    rows, pics = generate_rows()
    return f'''
        <h2>{origin} TO {dest}</h2>
        <table>
            {rows}
        </table>
        <hr>
        <a href="/">go back</a><hr>
        {pics}
    '''

