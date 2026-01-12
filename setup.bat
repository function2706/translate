@echo off
echo Creating virtual environment...
python -m venv venv

echo Activating venv...
call venv\Scripts\activate

echo Installing dependencies...
pip install --upgrade pip
pip install -r requirements.txt

echo Installing Argos translation model (en -^> ja)...
python setup_model.py

echo Setup complete.
pause
