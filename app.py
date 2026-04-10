import sys
sys.stdout.reconfigure(encoding='utf-8')

from flask import Flask, render_template, request, redirect, url_for
import os
import cv2
import uuid

app = Flask(__name__)


app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['SKETCH_FOLDER'] = 'static/sketches'

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['SKETCH_FOLDER'], exist_ok=True)

def convert_to_sketch(input_path, output_path):
    print("🖼️ Original Image Path:", input_path)
    image = cv2.imread(input_path)

    if image is None:
        print("⚠️ Error: Image not found or path invalid.")
        return False

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    inverted = cv2.bitwise_not(gray)
    blur = cv2.GaussianBlur(inverted, (25, 25), 0)
    inverted_blur = cv2.bitwise_not(blur)
    sketch = cv2.divide(gray, inverted_blur, scale=180.0)

    cv2.imwrite(output_path, sketch)
    print("✅ Sketch successfully saved at:", output_path)
    return True


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        file = request.files['image']
        if file and file.filename != '':
            # Add unique ID to prevent browser caching old broken images
            unique_id = str(uuid.uuid4())[:8]
            filename = f"{unique_id}_{file.filename}"
            upload_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            sketch_path = os.path.join(app.config['SKETCH_FOLDER'], f"sketch_{filename}")

            file.save(upload_path)
            print("📂 Image uploaded and saved at:", upload_path)

            success = convert_to_sketch(upload_path, sketch_path)
            if success:
                orig_route = url_for('static', filename=f"uploads/{filename}")
                sketch_route = url_for('static', filename=f"sketches/sketch_{filename}")
                return redirect(url_for('result', orig=orig_route, sketch=sketch_route))
    
    return render_template('upload.html')

@app.route('/result')
def result():
    orig = request.args.get('orig')
    sketch = request.args.get('sketch')
    return render_template('result.html', original_image=orig, sketch_image=sketch)

if __name__ == '__main__':
    app.run(debug=True)
