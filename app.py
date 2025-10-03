from flask import Flask, render_template, request, send_file
import qrcode
import os
from datetime import datetime

app = Flask(__name__)
QR_FOLDER = os.path.join("static", "qrcodes")
os.makedirs(QR_FOLDER, exist_ok=True)

@app.route('/', methods=['GET', 'POST'])
def index():
    img_path = None
    if request.method == 'POST':
        data = request.form['qrdata']
        if data.strip() != "":
            filename = datetime.now().strftime("%Y%m%d%H%M%S") + ".png"
            full_path = os.path.join(QR_FOLDER, filename)

            qr = qrcode.QRCode(version=1, box_size=10, border=4)
            qr.add_data(data)
            qr.make(fit=True)
            img = qr.make_image(fill='black', back_color='white')
            img.save(full_path)

            img_path = full_path.replace("\\", "/")  
    return render_template('index.html', img_path=img_path)

if __name__ == '__main__':
    app.run(debug=True)
