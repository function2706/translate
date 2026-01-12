from argostranslate import package

print("Checking available Argos packages...")

available = package.get_available_packages()
en_ja = [p for p in available if p.from_code == "en" and p.to_code == "ja"]

if not en_ja:
    print("English→Japanese model not found in available packages.")
    exit(1)

model = en_ja[0]
print(f"Downloading model: {model}")

path = model.download()
print("Installing model...")
package.install_from_path(path)

print("Model installation complete.")
