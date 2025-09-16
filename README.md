🔐 Secure File Encryption & Decryption Portal

A Flask-based web application that allows users to securely encrypt and decrypt files using AES-GCM encryption and PBKDF2 key derivation.
The portal ensures data confidentiality and enforces strong password policies to protect sensitive information.

✨ Features

🔒 AES-256 Encryption (GCM Mode) – ensures both confidentiality and integrity.
🔑 PBKDF2 Key Derivation – generates strong encryption keys from passwords with salt.
📝 Password Policy Enforcement – requires uppercase, lowercase, number, and special character.
📂 File Upload & Download – encrypted files saved with .enc extension, decrypted back to original.
💡 User-Friendly Interface – modern, professional UI with live password validation.
⚠️ Error Handling – incorrect password or corrupted file is rejected safely.

🚀 How to Run the Project

Clone this repository:
git clone https://github.com/USERNAME/secure-file-encryption-portal.git
cd secure-file-encryption-portal

Install dependencies:
pip install -r requirements.txt


Run the Flask app:
python SecureFile.py

Open in browser:
http://127.0.0.1:5000


📸 Screenshots (Add your images)

Encryption Success Popup
Decryption Success Popup
Project Folder Structure

📚 Skills Gained
Web development with Flask
Cryptography implementation (AES-GCM, PBKDF2)
Secure file handling & key management
Professional frontend design with password validation

📌 Future Enhancements
Add user login & authentication
Store encrypted files in cloud (AWS/GCP/Azure)
Multi-user file sharing with access control
Desktop/mobile version of the app
