# VehicleDamageDetector 🚗

A lightweight **YOLOv8-based vehicle damage detection** app with a simple **Streamlit** interface. This project can detect scratches, dents, broken lights, and other common car damages from a single image.

## Features

- Detects **17 types of damages**: bonnet, fender, taillight, door, bumper, etc.
- Easy-to-use **Streamlit web interface** – no coding required.
- Works on **single images**.
- **Lightweight and fast**, suitable for quick assessments.

## Project Structure

VehicleDamageDetector/
├── app.py # Main Streamlit app
├── best_car_damage.pt # YOLOv8 trained weights
├── data/
│ └── test/ # Sample images for testing
├── requirements.txt # Required Python packages
└── README.md # Project documentation

## Installation

1. **Clone this repository:**

git clone https://github.com/KothakapuAkshayaReddy/VehicleDamageDetector.git
cd VehicleDamageDetector

2. Create a virtual environment (recommended):

python -m venv venv

3. Activate the virtual environment:

----> On Windows:

.\venv\Scripts\activate

----> On Mac/Linux:

source venv/bin/activate

4. Upgrade pip:

pip install --upgrade pip

5. Install the required packages:

pip install -r requirements.txt

Note: Make sure you are using Python 3.11 for compatibility with YOLOv8 and other dependencies.

## Usage

----> Run the Streamlit app:

python -m streamlit run app.py

Open the displayed URL (usually http://localhost:8501) in your browser.

Upload a car image through the interface and wait for the model to detect damages. The app will show bounding boxes and damage types.

Sample Images

Place your test images inside data/test/ or upload them directly in the app interface.

The app supports images in .jpg, .png, and other common formats.

## Model

This project uses a YOLOv8 custom-trained model on car damage images.

The trained weights are included as best_car_damage.pt.

The model predicts 17 damage types with high accuracy and speed.

## Contribution

Contributions are welcome! If you want to improve the project, fix bugs, or add features, please fork the repository and create a pull request.

Ensure your changes do not break the existing detection pipeline.

## License

This project is open-source under the MIT License. You are free to use, modify, and distribute it for personal or educational purposes.

## Contact

Developer: Kothakapu Akshaya Reddy

Email: kothakapuakshayareddyreddy@gmail.com

GitHub: https://github.com/KothakapuAkshayaReddy

Made with ❤️ and Python, helping car owners and insurance companies save time and assess damage easily.
