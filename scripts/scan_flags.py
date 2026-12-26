import os

def strings(filename, min=4):
    with open(filename, errors="ignore") as f:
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

def scan_file(path):
    # print(f"Scanning {path}...")
    try:
        for s in strings(path):
            if "Arkavidia{" in s:
                print(f"MATCH in {path}: {s}")
    except Exception as e:
        pass

def scan_dir(dirname):
    for root, dirs, files in os.walk(dirname):
        for file in files:
            scan_file(os.path.join(root, file))

print("Scanning...")
scan_file("dist89/classes.dex")
scan_dir("dist76")
scan_dir("dist87")
