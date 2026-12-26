import zipfile
import os
import re

def extract_zip(zip_path, extract_to):
    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(extract_to)
        print(f"Successfully extracted {zip_path}")
    except Exception as e:
        print(f"Failed to extract {zip_path}: {e}")

def strings(filename, min=4):
    with open(filename, errors="ignore") as f:  # Python 3 default
        result = ""
        for c in f.read():
            if c in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789{}_!@#$%^&*()?-+=[]|;:,.<>":
                result += c
            else:
                if len(result) >= min:
                    yield result
                result = ""
        if len(result) >= min:
            yield result

def analyze_dex():
    dex_path = "dist89/classes.dex"
    if not os.path.exists(dex_path):
        print(f"{dex_path} not found")
        return

    print("Analyzing classes.dex for flags...")
    for s in strings(dex_path):
        if "Arkavidia" in s or "flag" in s or "KV" in s:
            print(f"Found string: {s}")

print("--- Processing dist76.zip ---")
extract_zip("dist76.zip", "dist76")

print("\n--- Processing dist89/classes.dex ---")
analyze_dex()
