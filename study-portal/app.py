from flask import Flask, render_template, request, redirect, url_for
import os

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

notes = []
assignments = []

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/notes', methods=['GET', 'POST'])
def notes_page():
    if request.method == 'POST':
        file = request.files['file']
        if file and file.filename:
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)
            notes.append(file.filename)
        return redirect(url_for('notes_page'))
    return render_template('notes.html', notes=notes)

@app.route('/assignments', methods=['GET', 'POST'])
def assignments_page():
    if request.method == 'POST':
        file = request.files['file']
        if file and file.filename:
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)
            assignments.append(file.filename)
        return redirect(url_for('assignments_page'))
    return render_template('assignments.html', assignments=assignments)

@app.route('/timetable')
def timetable_page():
    timetable = [
        {'day': 'Monday', 'time': '9:00 AM', 'subject': 'Python'},
        {'day': 'Monday', 'time': '11:00 AM', 'subject': 'DBMS'},
        {'day': 'Tuesday', 'time': '10:00 AM', 'subject': 'AI'},
        {'day': 'Wednesday', 'time': '2:00 PM', 'subject': 'Operating Systems'},
    ]
    return render_template('timetable.html', timetable=timetable)

if __name__ == '__main__':
    app.run(debug=True)