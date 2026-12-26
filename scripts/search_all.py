import os

def search_in_file(path):
    try:
        with open(path, "rb") as f:
            content = f.read()
            # Check for flag patterns
            if b"Arkavidia" in content or b"flag{" in content:
                print(f"MATCH in {path}")
                try:
                    text = content.decode('utf-8', errors='ignore')
                    # Find and print context
                    for keyword in ["Arkavidia", "flag{"]:
                        idx = text.find(keyword)
                        while idx != -1:
                            start = max(0, idx - 20)
                            end = min(len(text), idx + 50)
                            print(f"  Context: ...{text[start:end].replace(chr(10), ' ')}...")
                            idx = text.find(keyword, idx + 1)
                except:
                    pass
    except Exception as e:
        pass

def search_all_dirs():
    dirs = [d for d in os.listdir(".") if os.path.isdir(d) and d.startswith("dist")]
    print(f"Searching directories: {dirs}")
    
    for d in dirs:
        for root, _, files in os.walk(d):
            for file in files:
                search_in_file(os.path.join(root, file))

search_all_dirs()
