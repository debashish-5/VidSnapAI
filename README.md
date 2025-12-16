🎬 VidSnapAI

VidSnapAI is a full‑stack AI-powered web application that converts text into audio and then combines the generated audio with an image to create a reel-style video using FFmpeg. It is designed to be simple, fast, and beginner‑friendly while demonstrating real‑world backend + frontend integration.


---

🚀 Features

📝 Convert text input into audio (Text-to-Speech)

🖼️ Upload an image to use as video background

🎥 Automatically generate reel-style videos using FFmpeg

🌐 Web-based UI using HTML, CSS, and JavaScript

⚙️ Flask backend for processing and automation

📂 Organized file handling for user uploads



---

🧠 Tech Stack

Frontend

HTML

CSS

JavaScript


Backend

Python

Flask


Tools & Libraries

FFmpeg (for video generation)

Text-to-Speech (Python-based)



---

📁 Project Structure

VidSnapAI/
│
├── static/                 # CSS, JS, and static assets
├── templates/              # HTML templates
├── user_uploads/           # Uploaded images and generated outputs
├── __pycache__/            # Python cache files
├── .venv/                  # Virtual environment
│
├── main.py                 # Flask app entry point
├── generate_process.py     # Core video generation logic
├── text_to_audio.py        # Text-to-speech conversion
├── config.py               # Configuration settings
├── ffmpeg_command.txt      # Reference FFmpeg command
├── sample_input_ffmpeg.txt # Sample FFmpeg input
├── done.txt                # Process completion flag/log
└── README.md               # Project documentation


---

⚙️ How It Works

1. User enters text in the web interface


2. Text is converted into an audio file


3. User uploads an image


4. FFmpeg merges the image and audio into a video


5. Final reel-style video is generated and saved




---

🛠️ Installation & Setup

1️⃣ Clone the Repository

git clone https://github.com/debashish-5/VidSnapAI.git
cd VidSnapAI

2️⃣ Create & Activate Virtual Environment

python -m venv .venv
source .venv/bin/activate   # Linux / Mac
.venv\Scripts\activate      # Windows

3️⃣ Install Dependencies

pip install -r requirements.txt

4️⃣ Install FFmpeg

Download FFmpeg and add it to your system PATH

Verify installation:


ffmpeg -version

5️⃣ Run the Application

python main.py

Open your browser and go to:

http://127.0.0.1:5000/


---

📌 Use Case Examples

Short AI reels for social media

Automated motivational video generation

Content creation tools

Learning project for Flask + FFmpeg



---

📈 Future Enhancements

🎙️ Multiple voice options

🎞️ Video templates

🌍 Cloud deployment

📱 Mobile-friendly UI

🔊 Background music support



---

👨‍💻 Author

Debashish Parida
Aspiring Data Scientist & Full‑Stack Developer

GitHub: https://github.com/debashish-5



---

⭐ Support

If you like this project, give it a ⭐ on GitHub and share your feedback!
