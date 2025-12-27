
Smart Banana Leaf Disease Detection - Simulation (Visual Studio)

Structure:
- app/
  - templates/index.html   (project UI - provided)
  - static/*.json          (project specifications and sample data)
  - run.py                 (Flask app to serve UI and APIs)

How to run in Visual Studio:
1. Open Visual Studio and select 'Open a local folder...' then choose this folder: /mnt/data/SmartBananaLeaf_Simulation_VS
2. (Optional but recommended) Create a Python virtual environment:
   - Open a terminal in VS: python -m venv .venv
   - Activate: .venv\Scripts\activate
3. Install dependencies:
   - pip install -r requirements.txt
4. Run the app:
   - From terminal: python app\run.py
   - Or double-click run_in_visual_studio.bat

API Endpoints:
- GET / -> UI
- GET /api/specs -> project_specifications.json
- GET /api/sample_iot -> sample_iot_data.json
- GET /api/sample_prediction -> sample_prediction.json
- POST /api/predict -> returns simulated prediction (reads sample_prediction.json)

Notes:
- This is a simulation-only package. No real model weights are included.
- To integrate a real DenseNet-201 model, replace /api/predict implementation to load a model and run inference.
