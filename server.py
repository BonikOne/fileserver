from flask import Flask, send_from_directory, request, redirect, Response
import os

app = Flask(__name__)
BASE = "/home/ubuntu/Downloads"

# ---- АВТОРИЗАЦИЯ ----
def check_auth(username, password):
    return username == 'admin' and password == '1234'

def authenticate():
    return Response('Login required', 401, {'WWW-Authenticate': 'Basic realm="Login"'})

@app.before_request
def require_auth():
    auth = request.authorization
    if not auth or not check_auth(auth.username, auth.password):
        return authenticate()

# ---- СПИСОК ФАЙЛОВ ----
@app.route("/")
def index():
    files = os.listdir(BASE)
    html = "<h2>Files</h2>"
    for f in files:
        html += f"""
        <div>
            {f} 
            <a href="/download/{f}">[download]</a>
            <a href="/delete/{f}">[delete]</a>
        </div>
        """
    return html

# ---- СКАЧАТЬ ----
@app.route("/download/<path:filename>")
def download(filename):
    return send_from_directory(BASE, filename, as_attachment=True)

# ---- УДАЛИТЬ ----
@app.route("/delete/<path:filename>")
def delete(filename):
    os.remove(os.path.join(BASE, filename))
    return redirect("/")

app.run(host="0.0.0.0", port=8090)