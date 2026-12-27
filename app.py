from flask import Flask, render_template, request, redirect
import os, json
from datetime import datetime

app = Flask(__name__)
UPLOAD_FOLDER = 'static/uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

if not os.path.exists('reports.json'):
    with open('reports.json', 'w') as f:
        json.dump([], f)

def load_reports():
    try:
        with open('reports.json', 'r') as f:
            return json.load(f)
    except:
        return []

def save_reports(reports):
    with open('reports.json', 'w') as f:
        json.dump(reports, f, indent=2)

@app.route('/')
def home():
    reports = load_reports()
    return render_template('index.html', reports=reports)

@app.route('/report', methods=['GET', 'POST'])
def report():
    if request.method == 'GET':
        return '''
        <div style="font-family:Arial; text-align:center; background:#eef6f0; min-height:100vh; padding:30px;">
            <h1 style="color:#2e5d3a;">Garbage Report</h1>
            <img src="/static/girl.png.jpeg" width="180">
            <p style="font-weight:bold; color:#555;">Put Trash in the Dustbin</p>
            <form action="/report" method="POST" enctype="multipart/form-data" style="max-width:380px; margin:auto; text-align:left;">
                <p style="text-align:center;">Area Name:</p>
                <input type="text" name="area" required style="width:100%; padding:12px; border-radius:8px; border:1px solid #ccc; box-sizing:border-box;">
                <p style="text-align:center; margin-top:18px;">Problem Description:</p>
                <textarea name="problem" required style="width:100%; padding:12px; border-radius:8px; border:1px solid #ccc; height:70px; box-sizing:border-box;"></textarea>
                <p style="text-align:center; margin-top:15px;">Photo:<br><input type="file" name="photo"></p>
                <div style="text-align:center; margin-top:20px;">
                    <button type="submit" style="background:#28a745; color:white; padding:12px 25px; border:none; border-radius:8px; font-size:16px;">Submit Report</button>
                </div>
            </form>
            <br><a href="/" style="color:#6a5acd;">Back to Home</a>
        </div>
        '''
    area = request.form.get('area')
    problem = request.form.get('problem')
    photo = request.files.get('photo')
    photo_path = None
    if photo and photo.filename != '':
        filename = datetime.now().strftime("%Y%m%d%H%M%S_") + photo.filename
        photo.save(os.path.join(UPLOAD_FOLDER, filename))
        photo_path = f"uploads/{filename}"
    reports = load_reports()
    reports.insert(0, {'id': len(reports)+1, 'area': area, 'problem': problem, 'photo': photo_path, 'status': 'Pending', 'date': datetime.now().strftime("%Y-%m-%d %H:%M")})
    save_reports(reports)
    return redirect('/')

@app.route('/mark_cleaned/<int:index>')
def mark_cleaned(index):
    reports = load_reports()
    if 0 <= index < len(reports):
        reports[index]['status'] = 'Cleaned'
    save_reports(reports)
    return redirect('/')
@app.route('/delete/<int:index>')
def delete_report(index):
    reports = load_reports()
    if 0 <= index < len(reports):
        del reports[index]
    save_reports(reports)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)