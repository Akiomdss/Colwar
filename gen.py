import time, sys

SECRET = "AKIOMODS-SECRET-CAMBIAME-2026"
D = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def b36(n):
    o = ""
    while True:
        n, r = divmod(n, 36)
        o = D[r] + o
        if n < 1:
            return o

def H(s):
    x = 5381
    for c in s.encode():
        x = (x * 33 + c) % 2147483647
    return x

def sign(e, h):
    a = f"{SECRET}:{e}:{h}"
    b = f"{h}:{e}:{SECRET}#2"
    return (b36(H(a)).rjust(6, "0") + b36(H(b)).rjust(6, "0"))[:8]

dias = int(sys.argv[1]) if len(sys.argv) > 1 else 7
hw = sys.argv[2] if len(sys.argv) > 2 else "ANY"
e = b36(int(time.time()) + dias * 86400)
print(f"AKIO-{e}-{hw}-{sign(e, hw)}")
