import sys
# Ensure Unicode (UTF-8) output — fixes UnicodeEncodeError in Windows
sys.stdout.reconfigure(encoding='utf-8')

from flask import Flask, render_template, request
import os
import cv2
from datetime import datetime
import mysql.connector

app = Flask(__name__)

# -------------------- Folders --------------------
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['SKETCH_FOLDER'] = 'static/sketches'

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['SKETCH_FOLDER'], exist_ok=True)

# -------------------- MySQL Database --------------------
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Ayush@123",   # ← replace with your actual password if different
    database="image_sketch_db"
)
cursor = mydb.cursor()

# -------------------- Convert to Sketch --------------------
def convert_to_sketch(input_path, output_path):
    print("🖼️ Original Image Path:", input_path)
    image = cv2.imread(input_path)

    if image is None:
        print("⚠️ Error: Image not found or path invalid.")
        return False

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    inverted = cv2.bitwise_not(gray)
    blur = cv2.GaussianBlur(inverted, (21, 21), 0)
    inverted_blur = cv2.bitwise_not(blur)
    sketch = cv2.divide(gray, inverted_blur, scale=256.0)

    cv2.imwrite(output_path, sketch)
    print("✅ Sketch successfully saved at:", output_path)
    return True

# -------------------- Routes --------------------
@app.route('/', methods=['GET', 'POST'])
def index():
    sketch_path = None
    original_path = None

    if request.method == 'POST':
        file = request.files['image']
        if file and file.filename != '':
            filename = file.filename
            upload_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            sketch_path = os.path.join(app.config['SKETCH_FOLDER'], f"sketch_{filename}")

            # Save image
            file.save(upload_path)
            print("📂 Image uploaded and saved at:", upload_path)

            # Convert to sketch
            success = convert_to_sketch(upload_path, sketch_path)
            if success:
                sql = "INSERT INTO images (original_path, sketch_path, upload_time) VALUES (%s, %s, %s)"
                val = (upload_path, sketch_path, datetime.now())
                cursor.execute(sql, val)
                mydb.commit()
                print("💾 Data saved to MySQL successfully!")

                # URLs for HTML display
                original_path = f"/{upload_path}"
                sketch_path = f"/{sketch_path}"
    
    return render_template('index.html', original_image=original_path, sketch_image=sketch_path)

# -------------------- Run App --------------------
if __name__ == '__main__':
    app.run(debug=True)
