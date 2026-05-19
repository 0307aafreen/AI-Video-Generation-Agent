AI Video Generation Agent

An AI-powered video generation system built using FastAPI, OpenCV, HTML, CSS, and JavaScript. The application accepts user prompts, generates a cinematic story flow, creates visuals, renders a downloadable video, and displays the generated output on the frontend

Features
Accepts user prompts
Generates AI-based story flow
Creates dynamic visual video output
FastAPI backend architecture
Frontend interaction using HTML/CSS/JavaScript
Modular backend structure
Video rendering and downloadable output
Real-time API communication

Tech Stack
Backend
FastAPI
Python
OpenCV
NumPy
Uvicorn
Frontend
HTML
CSS
JavaScript

AI-Video-Generation-Agent
│
├── BACKEND
│   ├── main.py
│   ├── services
│   │   ├── video_service.py
│   │   └── script_service.py
│   └── outputs
│
├── frontend
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── .gitignore
└── README.md

User Prompt
    ↓
Frontend UI
    ↓
FastAPI API Request
    ↓
Script Generation
    ↓
Visual Frame Generation
    ↓
Video Rendering using OpenCV
    ↓
Generated Video Saved
    ↓
Frontend Displays Final Video

 Explanation

The frontend collects the user prompt and sends it to the FastAPI backend through API calls. The backend processes the prompt, generates a story flow, creates visual frames using OpenCV, and renders the final video output. The generated video is stored inside the outputs folder and served back to the frontend using static file hosting.
The project follows a modular backend architecture where video generation and script generation logic are separated into service files for better scalability and maintainability.
