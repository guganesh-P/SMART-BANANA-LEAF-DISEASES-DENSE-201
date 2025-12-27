@echo off
REM Activate virtualenv if needed. Create one with: python -m venv .venv
if exist .venv\Scripts\activate.bat (
  call .venv\Scripts\activate.bat
) else (
  echo Virtual environment not found. It's recommended to create one: python -m venv .venv
)
pip install -r requirements.txt
python app\run.py
