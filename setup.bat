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

echo Downloading NLLB/M2M100 models (first run only)...
python - <<EOF
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
print("Downloading NLLB model...")
AutoTokenizer.from_pretrained("facebook/nllb-200-distilled-600M")
AutoModelForSeq2SeqLM.from_pretrained("facebook/nllb-200-distilled-600M")
print("Done.")
EOF

echo Setup complete.
pause
