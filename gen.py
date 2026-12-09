import os, time

SECRET = os.environ.get("AKIO_SECRET") or "akio-fijo-2026-cambiar"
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

def key(epoch):
    h = H(f"{SECRET}:{epoch}")
    return f"AKIO-{b36(h % (36**4)).zfill(4)}-{b36(H(str(h) + SECRET))[:6]}"

actual = int(time.time()) // 1800
with open("key.txt", "w") as f:
    f.write(key(actual) + "\n" + key(actual - 1) + "\n")
