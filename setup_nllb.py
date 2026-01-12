from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

print("Checking available NLLB packages...")

print("Downloading/Installing NLLB model (first run only)...")
AutoTokenizer.from_pretrained("facebook/nllb-200-distilled-600M")
AutoModelForSeq2SeqLM.from_pretrained("facebook/nllb-200-distilled-600M")

print("Model installation complete.")
