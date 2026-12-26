import marshal
import zlib
import base64
import os

def try_decode(data):
    # Try Base64
    try:
        dec = base64.b64decode(data)
        print("Base64 decode successful")
        return dec
    except:
        pass
    try:
        dec = base64.b64decode(data[::-1])
        print("Reversed Base64 decode successful")
        return dec
    except:
        pass

def inspect(path):
    with open(path, "rb") as f:
        data = f.read()

    for i in range(32):
        try:
            obj = marshal.loads(data[i:])
            if hasattr(obj, 'co_consts'):
                print(f"--- Code object at offset {i} ---")
                for idx, const in enumerate(obj.co_consts):
                    if isinstance(const, bytes):
                        fname = f"const_{i}_{idx}.bin"
                        with open(fname, "wb") as f:
                            f.write(const)
                        print(f"Saved byte const {idx} to {fname} (len {len(const)})")
                        try_decode(const)
        except:
            pass

inspect("dist87/chall.pyc")
