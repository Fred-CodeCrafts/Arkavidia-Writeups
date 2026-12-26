import zipfile
import tarfile
import os

def extract(path, dest):
    if not os.path.exists(path):
        print(f"File not found: {path}")
        return

    print(f"Extracting {path}...")
    try:
        if path.endswith(".zip"):
            with zipfile.ZipFile(path, 'r') as ref:
                ref.extractall(dest)
        elif path.endswith(".tar.gz") or path.endswith(".tgz"):
            with tarfile.open(path, "r:gz") as ref:
                ref.extractall(dest)
        print(f"Extracted to {dest}")
    except Exception as e:
        print(f"Error extracting {path}: {e}")

def search_flag(dirname):
    print(f"Searching {dirname} for flags...")
    for root, dirs, files in os.walk(dirname):
        for file in files:
            path = os.path.join(root, file)
            try:
                with open(path, "rb") as f:
                    content = f.read()
                    if b"Arkavidia" in content or b"flag{" in content:
                        print(f"MATCH in {path}")
                        try:
                            # Try to print surrounding text
                            text = content.decode('utf-8', errors='ignore')
                            if "Arkavidia" in text:
                                idx = text.find("Arkavidia")
                                print(f"Context: {text[idx:idx+50]}")
                            if "flag{" in text:
                                idx = text.find("flag{")
                                print(f"Context: {text[idx:idx+50]}")
                        except:
                            pass
            except Exception as e:
                pass

extract("dist79.tar.gz", "dist79")
search_flag("dist79")

extract("dist84.zip", "dist84")
search_flag("dist84")

print("Searching dist89 for strings.xml...")
for root, dirs, files in os.walk("dist89"):
    for file in files:
        if file == "strings.xml":
            print(f"Found strings.xml at {os.path.join(root, file)}")
            search_flag(os.path.join(root, file))
