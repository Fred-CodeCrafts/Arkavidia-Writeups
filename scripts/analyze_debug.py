import base64
import marshal
import dis
import zlib
import sys
import os

print(f"CWD: {os.getcwd()}")
print("Directory listing:")
print(os.listdir("."))

filename = "const_10_0.bin"
if not os.path.exists(filename):
    print(f"{filename} NOT FOUND")
else:
    print(f"{filename} FOUND")
    analyze_payload_logic(filename)

def analyze_payload_logic(fname):
    out_file = "disasm_payload.txt"
    try:
        with open(fname, "rb") as f:
            data = f.read()
        
        decoded = base64.b64decode(data[::-1])
        code = marshal.loads(decoded)
        
        with open(out_file, "w", encoding="utf-8") as out:
            out.write("--- Inner Code ---\n")
            old = sys.stdout
            sys.stdout = out
            dis.dis(code)
            sys.stdout = old
        print(f"Success: Wrote {out_file}")
    except Exception as e:
        print(f"Error: {e}")

