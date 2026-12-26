from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <h1>Report App Working!</h1>
    <form method="POST" action="/report">
        Name: <input name="name"><br><br>
        Report: <input name="report"><br><br>
        <button>Submit</button>
    </form>
    '''

@app.route('/report', methods=['POST'])
def report():
    name = request.form.get('name')
    report = request.form.get('report')
    return f'<h1>Report Saved!</h1><p>Name: {name}</p><p>Report: {report}</p><a href="/">Back</a>'

if __name__ == '__main__':
    app.run()
