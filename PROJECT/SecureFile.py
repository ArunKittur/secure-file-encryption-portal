from flask import Flask, render_template, request, send_file, redirect, url_for, flash
from werkzeug.utils import secure_filename
from Crypto.Cipher import AES
from Crypto.Protocol.KDF import PBKDF2
import os, re, io

app = Flask(__name__)
app.secret_key = "supersecretkey"
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Password policy check
def check_password_policy(pw):
    if (len(pw) < 8 or
        not re.search(r"[A-Z]", pw) or
        not re.search(r"[a-z]", pw) or
        not re.search(r"\d", pw) or
        not re.search(r"[!@#$%^&*]", pw)):
        return False
    return True

# AES encryption/decryption helpers
def encrypt_file(file_data, password):
    salt = os.urandom(16)
    key = PBKDF2(password, salt, dkLen=32, count=100000)
    cipher = AES.new(key, AES.MODE_GCM)
    ciphertext, tag = cipher.encrypt_and_digest(file_data)
    return salt + cipher.nonce + tag + ciphertext

def decrypt_file(enc_data, password):
    try:
        salt, nonce, tag, ciphertext = enc_data[:16], enc_data[16:32], enc_data[32:48], enc_data[48:]
        key = PBKDF2(password, salt, dkLen=32, count=100000)
        cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
        return cipher.decrypt_and_verify(ciphertext, tag)
    except Exception:
        return None

# Routes
@app.route('/')
def index():
    return render_template("index.html")

@app.route('/upload', methods=['POST'])
def upload():
    f = request.files.get('file')
    pw = request.form.get('encrypt_password')
    pwc = request.form.get('encrypt_password_confirm')

    if not f or not pw:
        flash("⚠ Missing file or password", "danger")
        return redirect(url_for('index'))
    if pw != pwc:
        flash("⚠ Passwords do not match", "danger")
        return redirect(url_for('index'))
    if not check_password_policy(pw):
        flash("⚠ Password does not meet security policy", "danger")
        return redirect(url_for('index'))

    file_data = f.read()
    encrypted = encrypt_file(file_data, pw)

    out_filename = secure_filename(f.filename) + ".enc"
    out_path = os.path.join(UPLOAD_FOLDER, out_filename)
    with open(out_path, "wb") as out_f:
        out_f.write(encrypted)

    return send_file(
        io.BytesIO(encrypted),
        as_attachment=True,
        download_name=out_filename,
        mimetype="application/octet-stream"
    )

@app.route('/decrypt', methods=['POST'])
def decrypt():
    f = request.files.get('file_id')
    pw = request.form.get('decrypt_password')

    if not f or not pw:
        flash("⚠ Missing file or password", "danger")
        return redirect(url_for('index'))

    enc_data = f.read()
    decrypted = decrypt_file(enc_data, pw)
    if decrypted is None:
        flash("⚠ Incorrect password or file corrupted", "danger")
        return redirect(url_for('index'))

    out_filename = secure_filename(f.filename.replace(".enc", ""))

    return send_file(
        io.BytesIO(decrypted),
        as_attachment=True,
        download_name=out_filename,
        mimetype="application/octet-stream"
    )

if __name__ == "__main__":
    app.run(debug=True)
