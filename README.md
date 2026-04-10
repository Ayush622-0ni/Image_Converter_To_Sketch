# 🎨 Premium Image to Sketch Converter

Welcome to the **Premium Image to Sketch Converter**! This is a state-of-the-art web application that instantly transforms standard photographs into beautiful, hand-drawn style pencil sketches. 

It features an ultra-premium, dark-themed 3D user interface, hardware-level image processing, and full deployment readiness for the modern web.

## ✨ Features
*   **Instant Sketch Generation:** Powered by OpenCV, the app mathematically converts any image into a high-quality pencil sketch in milliseconds.
*   **3D Interactive UI:** Experience a stunning, glassmorphism-inspired dark mode interface with 3D tilt effects, floating particles, and neon accents.
*   **One-Click Download:** Users can instantly download their generated sketches straight to their devices without right-clicking.
*   **Render Ready:** Configured to be perfectly deployed to the Render cloud hosting service out of the box using Gunicorn.
*   **Anti-Caching System:** Smart UUID implementation to prevent annoying browser caching bugs when processing files.

## 🛠️ Technology Stack
*   **Backend:** Python 3, Flask, Gunicorn
*   **Computer Vision:** OpenCV (opencv-python-headless)
*   **Frontend:** HTML5, Premium Vanilla CSS (3D Transforms, Animations)

---

## 🚀 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone <your-github-repo-url>
   cd "Image converter to sketch"
   ```

2. **Install Dependencies:**
   Ensure you have Python installed. Then run:
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the Application:**
   ```bash
   python app.py
   ```
   *The app will be live at `http://127.0.0.1:5000`*

---

## 🌐 Deploying to Render (Public Link)

This project has been specifically optimized for deployment on the **Render Free Tier**.

1. Push this entire project folder to a GitHub repository.
2. Sign in to [Render](https://render.com/).
3. Click **New** -> **Web Service**.
4. Connect the GitHub repository you just created.
5. Apply the following settings:
   *   **Environment:** Python 3
   *   **Build Command:** `pip install -r requirements.txt`
   *   **Start Command:** `gunicorn app:app` (or let Render use the included `Procfile`)
   *   **Instance Type:** Free
6. Click **Create Web Service**. 

Within minutes, your project will be assigned a live `.onrender.com` URL so anyone in the world can generate sketches!

*Note: The Render Free Tier uses an ephemeral filesystem. Sketch files are deleted automatically after the server sleeps, saving cloud space!*
