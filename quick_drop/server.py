from flask import Flask, render_template, request, redirect, url_for, send_from_directory,session
import os

app = Flask(__name__)
app.secret_key = "secret123"  # change later for security

# 📁 Folder setup
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# 🔐 Simple password
PASSWORD = "1234"


# ---------------- LOGIN ----------------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if request.form.get("password") == PASSWORD:
            session["logged_in"] = True
            return redirect(url_for("home"))

    return render_template("login.html")


# ---------------- HOME ----------------
@app.route("/home")
def home():
    if not session.get("logged_in"):
        return redirect(url_for("login"))

    files = os.listdir(UPLOAD_FOLDER)
    return render_template("index.html", files=files)


# ---------------- UPLOAD ----------------
@app.route("/upload", methods=["POST"])
def upload():
    if not session.get("logged_in"):
        return redirect(url_for("login"))

    file = request.files.get("file")

    if file and file.filename:
        filename = file.filename.strip()

        filepath = os.path.join(UPLOAD_FOLDER, filename)
        file.save(filepath)

    return redirect(url_for("home"))


# ---------------- DOWNLOAD ----------------
@app.route("/download/<path:filename>")
def download(filename):
    if not session.get("logged_in"):
        return redirect(url_for("login"))

    file_path = os.path.join(UPLOAD_FOLDER, filename)

    if os.path.exists(file_path):
        return send_from_directory(UPLOAD_FOLDER, filename, as_attachment=True)
    else:
        return "File not found", 404


# ---------------- DELETE ----------------
@app.route("/delete/<path:filename>")
def delete(filename):
    if not session.get("logged_in"):
        return redirect(url_for("login"))

    file_path = os.path.join(UPLOAD_FOLDER, filename)

    if os.path.exists(file_path):
        os.remove(file_path)

    return redirect(url_for("home"))


# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)