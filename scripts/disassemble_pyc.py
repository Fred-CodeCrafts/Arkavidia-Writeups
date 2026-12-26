import marshal
import dis
import sys
import os

def disassemble_to_file(path, out_file):
    print(f"Analyzing {path} -> {out_file}")
    if not os.path.exists(path):
        print(f"File not found: {path}")
        return

    with open(path, "rb") as f:
        data = f.read()
    
    with open(out_file, "w", encoding="utf-8") as out:
        # Brute force offset
        found = False
        for i in range(64):
            try:
                code = marshal.loads(data[i:])
                out.write(f"--- SUCCESS at offset {i} ---\n")
                
                # Capture dis output
                original_stdout = sys.stdout
                sys.stdout = out
                try:
                    dis.dis(code)
                    print("\n--- Constants ---")
                    print(code.co_consts)
                    print("\n--- Names ---")
                    print(code.co_names)
                finally:
                    sys.stdout = original_stdout
                
                found = True
                break
            except Exception:
                pass
        
        if not found:
            out.write("Failed to find valid code object.")
            print("Failed.")
        else:
            print("Success.")

if os.path.exists("dist87/chall.pyc"):
    disassemble_to_file("dist87/chall.pyc", "code_final.txt")
elif os.path.exists("chall.pyc"):
    disassemble_to_file("chall.pyc", "code_final.txt")
else:
    print("chall.pyc not found in likely locations")
