# Smart Waste Assistant

An AI-powered waste identification and waste segregation assistant that uses a webcam, computer vision, and voice assistance to help users identify waste materials and dispose of them in the appropriate bins.

## Features

- **Real-time Webcam Capture:** Captures waste items using a webcam.
- **AI-Based Waste Detection:** Uses a Roboflow workflow to identify waste materials.
- **Smart Bin Recommendation:** Recommends the appropriate waste bin based on the detected material.
- **Multilingual Voice Assistance:** Provides voice announcements in English, Hindi, and Malayalam.
- **Waste Segregation Guidance:** Displays disposal instructions to encourage proper waste management.

## Technologies Used

- Python
- OpenCV
- Roboflow
- Inference SDK
- gTTS
- Pygame
- python-dotenv

## Project Structure

```text
Smart-Waste-Assistant/
│
├── webcam_roboflow.py
├── waste_classifier.py
├── voice_assistant.py
├── .gitignore
├── .env
└── README.md
```

**Note:** The `.env` file is for local configuration only and must not be uploaded to GitHub.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Smart-Waste-Assistant.git
cd Smart-Waste-Assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install opencv-python inference-sdk python-dotenv gTTS pygame
```

### 5. Configure the Roboflow API Key

Create a `.env` file in the project directory and add:

```env
ROBOFLOW_API_KEY=your_roboflow_api_key
```

Replace the placeholder with your own Roboflow API key.

**Important:** Never share your API key or upload your `.env` file to GitHub.

### 6. Run the project

```bash
python webcam_roboflow.py
```

## How It Works

1. The webcam captures an image of a waste item.
2. The image is sent to the Roboflow workflow for AI-based detection.
3. The detected material is identified.
4. The waste classifier recommends a suitable disposal bin.
5. The system displays the result and provides a voice announcement in multiple languages.

## Future Enhancements

- Improve waste detection for more locally available waste materials.
- Add a visual interface for displaying detection results.
- Introduce additional Indian languages.
- Improve the handling of unknown waste materials.
- Add waste management statistics and reporting.

## Author

Developed as a project focused on AI-powered waste identification and responsible waste segregation.