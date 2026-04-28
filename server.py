from flask import Flask, request, Response, redirect
import os

app = Flask(__name__)
BASE = "/home/ubuntu/Downloads"

# -------------------------
# АВТОРИЗАЦИЯ (простая)
# -------------------------
def check_auth(username, password):
    return username == "admin" and password == "1234"

def authenticate():
    return Response(
        "Login required",
        401,
        {"WWW-Authenticate": 'Basic realm="Login"'}
    )

@app.before_request
def require_auth():
    auth = request.authorization
    if not auth or not check_auth(auth.username, auth.password):
        return authenticate()

# -------------------------
# СПИСОК ФАЙЛОВ
# -------------------------
@app.route("/")
def index():
    files = sorted(os.listdir(BASE), reverse=True)

    html = "<h2>Files</h2>"

    for f in files:
        html += f"""
        <div>
            {f}
            <a href="/download/{f}">download</a>
            <a href="/delete/{f}">delete</a>
        </div>
        """

    return html

# -------------------------
# СКАЧИВАНИЕ (НЕ ОБРАБАТЫВАЕМ ФАЙЛ В FLASK)
# -------------------------
@app.route("/download/<path:filename>")
def download(filename):
    # просто редирект в nginx
    return redirect(f"/download/{filename}")

# -------------------------
# УДАЛЕНИЕ
# -------------------------
@app.route("/delete/<path:filename>")
def delete(filename):
    path = os.path.join(BASE, filename)
    if os.path.exists(path):
        os.remove(path)
    return redirect("/")

# -------------------------
# ЗАПУСК (ВАЖНО)
# -------------------------
if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=8090,
        threaded=True
    )