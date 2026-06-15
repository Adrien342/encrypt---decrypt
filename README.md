# 🔐 Flask Text Encryptor & Decryptor

A simple web-based encryption and decryption application built with **Python** and **Flask**. This project allows users to enter a message and a shift value, encrypt the message, and instantly decrypt it back to verify the result.

## 🚀 Features

* Encrypt text using a custom character-shifting algorithm
* Decrypt encrypted text back to the original message
* User-friendly web interface built with Flask
* Real-time encryption and decryption results
* Lightweight and beginner-friendly project

## 🛠️ Technologies Used

* Python 3
* Flask
* HTML
* CSS (optional for styling)

## 📂 Project Structure

```
encrypt-decrypt/
│
├── app.py
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── requirements.txt
└── README.md
```

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/encrypt-decrypt.git
cd encrypt-decrypt
```

### 2. Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate the environment:

**Windows**

```bash
venv\Scripts\activate
```

**Mac/Linux**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install flask
```

or

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

## 🔍 How It Works

### Encryption

Each character in the text is converted to its ASCII value using `ord()`, shifted by the specified amount, and converted back to a character using `chr()`.

```python
new_char = chr((ord(char) + shift) % 256)
```

### Decryption

The process is reversed by subtracting the shift value.

```python
new_char = chr((ord(char) - shift) % 256)
```

## 💡 Example

**Input**

```
Message: Hello World
Shift: 3
```

**Encrypted Output**

```
Khoor#Zruog
```

**Decrypted Output**

```
Hello World
```

## 🎯 Learning Outcomes

This project helped practice:

* Flask routing
* HTML form handling
* POST and GET requests
* Python string manipulation
* ASCII character encoding
* Web application development fundamentals

## 🔮 Future Improvements

* Add multiple encryption algorithms
* Improve UI design with Bootstrap
* Store encryption history
* Add file encryption support
* Add user authentication

## 👨‍💻 Author

**Adrien Hategekimana**

Aspiring Software Developer | Python & JavaScript Learner | Cybersecurity Enthusiast

---

⭐ If you found this project helpful, consider giving it a star on GitHub!
