from flask import Flask, render_template, request
import uuid

app = Flask(__name__)

# In-memory storage
complaints = {}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/complaint', methods=['GET', 'POST'])
def complaint():
    if request.method == 'POST':
        cid = str(uuid.uuid4())[:8]

        complaints[cid] = {
            'name': request.form['name'],
            'category': request.form['category'],
            'message': request.form['message'],
            'status': 'Submitted',
            'work': ''
        }
        return render_template('success.html', cid=cid)

    return render_template('complaint.html')

@app.route('/track')
def track():
    return render_template('track.html', error=None)

@app.route('/status', methods=['POST'])
def status():
    cid = request.form['cid']
    if cid in complaints:
        return render_template('status.html', c=complaints[cid], cid=cid)
    else:
        return render_template('track.html', error="❌ Invalid or Wrong Complaint ID")

@app.route('/admin', methods=['GET', 'POST'])
def admin():
    if request.method == 'POST':
        cid = request.form['cid']
        if cid in complaints:
            complaints[cid]['status'] = request.form['status']
            complaints[cid]['work'] = request.form['work']

    return render_template('admin.html', complaints=complaints)

@app.route('/view/<cid>')
def view(cid):
    if cid in complaints:
        return render_template('view.html', c=complaints[cid], cid=cid)
    return "Not Found"

if __name__ == '__main__':
    app.run(debug=True)
