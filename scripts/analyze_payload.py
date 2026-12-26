import base64
import marshal
import dis
import zlib
import sys
import os

def analyze():
    out_file = "disasm_payload.txt"
    print(f"Analyzing to {out_file}")
    
    if not os.path.exists("const_10_0.bin"):
        print("const_10_0.bin not found")
        return

    with open("const_10_0.bin", "rb") as f:
        data = f.read()
            
    # Reverse and Decode
    try:
        decoded = base64.b64decode(data[::-1])
    except Exception as e:
        print(f"Decode failed: {e}")
        return

    payload = decoded
    
    with open(out_file, "w", encoding="utf-8") as out:
        try:
            code = marshal.loads(payload)
            out.write("--- Inner Code Disassembly ---\n")
            
            # Redirect stdout
            old = sys.stdout
            sys.stdout = out
            try:
                dis.dis(code)
                print("\n--- Inner Constants ---")
                print(code.co_consts)
                print("\n--- Inner Names ---")
                print(code.co_names)
            finally:
                sys.stdout = old
            print("Success: Disassembled to file.")
                
        except Exception as e:
            out.write(f"Marshal failed: {e}\n")
            print(f"Marshal failed: {e}")

analyze()
