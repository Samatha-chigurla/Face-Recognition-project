**Face Recognition System using OpenCV**

This project implements a real-time Face Recognition system using OpenCV.  
It detects faces through webcam input, compares them with a locally stored dataset, and displays the recognized person's name.


**Features**

\- Real-time face detection using Haar Cascade

\- Custom dataset generation using webcam

\- Face recognition using OpenCV

\- Displays name of recognized person

\- Simple and lightweight implementation


**Technologies Used**
\- Python

\- OpenCV

\- NumPy



**Project Structure**

Face-Recognition/

│

├── dataset/                # (Not uploaded - stores captured face images)

├── face\_dataset.py         # Script to collect face images

├── face\_recognition.py     # Script to recognize face

├── requirements.txt

└── README.md



🔹 How to Run


1️⃣ Install Dependencies

pip install -r requirements.txt

2️⃣ Collect Face Dataset

Run:

python face\_dataset.py

This will:

\- Open webcam

\- Capture face images

\- Store them locally in dataset folder

3️⃣ Train \& Recognize Face

Run:
python face\_recognition.py

The system will:

\- Detect face

\- Compare with stored dataset

\- Display the recognized name


Dataset Note
The dataset images are not included in this repository due to privacy reasons.  

You can generate your own dataset by running the dataset collection script.



**Future Improvements**

\- Add multiple user support

\- Improve accuracy using deep learning models

\- Deploy as a web application using Streamlit

\- Add database integration (MongoDB / MySQL)



**Author**

Samatha_chigurla



