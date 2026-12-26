from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <h1>🗑️ Smart Garbage Disposal</h1>
    <p>Bin full-a irundha inga report pannunga!</p>
    <form method="POST" action="/report">
        Area Name: <input name="name"><br><br>
        Bin Location: <input name="location"><br><br>
        Bin Status: <select name="report">
            <option>Bin Full</option>
            <option>Bin Half Full</option>
            <option>Garbage Outside Bin</option>
        </select><br><br>
        <button>Report Garbage</button>
    </form>
    '''

@app.route('/report', methods=['POST'])
def report():
    name = request.form.get('name')
    location = request.form.get('location')
    report = request.form.get('report')
    return f'<h1>Report Saved!</h1><p>Area: {name}</p><p>Location: {location}</p><p>Status: {report}</p><a href="/">Back</a>'

if __name__ == '__main__':
    app.run()
