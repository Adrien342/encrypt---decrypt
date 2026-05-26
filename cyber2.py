from flask import Flask, request,render_template
app = Flask(__name__)

def encrypt(text, shift):
  encrypted_text = ""
  for char in text:
    new_char = chr ((ord(char) + shift) % 256)
    encrypted_text += new_char
  return encrypted_text

def decrypt(encrypted_text, shift):
  decrypted_text = ""
  for char in encrypted_text:
    new_char = chr ((ord(char) - shift) % 256)
    decrypted_text += new_char
  return decrypted_text
@app.route('/', methods=['GET', 'POST'])
def home():
  encrypted_text = ""
  decrypted_text = "" 
  if request.method == 'POST':
    text = request.form['message']
    shift = int(request.form['shift'])
    encrypted_text = encrypt(text, shift)
    decrypted_text = decrypt(encrypted_text, shift)
    return render_template('index.html', encrypted_text=encrypted_text, decrypted_text=decrypted_text)
  return render_template('index.html')

if __name__ == "__main__":
    app.run(debug=True)





  