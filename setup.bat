@echo off
echo Creating virtual environment...
python -m venv venv

echo Activating venv...
call venv\Scripts\activate

echo Installing dependencies...
pip install --upgrade pip
pip install -r requirements.txt

echo Installing translation model...
python setup_argos.py
python setup_nllb.py

echo Setup complete.
pause
