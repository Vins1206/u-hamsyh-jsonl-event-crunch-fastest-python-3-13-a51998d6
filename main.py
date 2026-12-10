import os
import sys


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        name = names[0]
        for n in names:
            if n.endswith(".in"):
                name = n
                break
        with open("/input/" + name, "rb") as f:
            data = f.read()
        stem = name[:-3] if name.endswith(".in") else name
        out_path = "/output/" + stem + ".out"
        to_file = True
    elif len(sys.argv) > 1:
        with open(sys.argv[1], "rb") as f:
            data = f.read()
        to_file = False
    else:
        data = sys.stdin.buffer.read()
        to_file = False

    lines = data.split(b"\n")
    if lines and not lines[-1]:
        lines.pop()

    d = {}
    for line in lines:
        p = line.split(b'"')
        k1 = p[1]
        if k1 == b"service":
            sv = p[3]
            if p[5] == b"status":
                err = 1 if p[7] == b"err" else 0
                ms = int(p[10][1:-1])
            else:
                ms = int(p[6][1:-1])
                err = 1 if p[9] == b"err" else 0
        elif k1 == b"status":
            err = 1 if p[3] == b"err" else 0
            if p[5] == b"service":
                sv = p[7]
                ms = int(p[10][1:-1])
            else:
                ms = int(p[6][1:-1])
                sv = p[9]
        else:
            ms = int(p[2][1:-1])
            if p[3] == b"service":
                sv = p[5]
                err = 1 if p[9] == b"err" else 0
            else:
                err = 1 if p[5] == b"err" else 0
                sv = p[9]
        try:
            a = d[sv]
        except KeyError:
            d[sv] = [1, err, ms, ms]
        else:
            a[0] += 1
            a[1] += err
            a[2] += ms
            if ms > a[3]:
                a[3] = ms

    out = "\n".join(
        f"{s.decode()},{a[0]},{a[1]},{a[2]},{a[3]}" for s, a in sorted(d.items())
    )
    if out:
        out += "\n"
    blob = out.encode()
    if to_file:
        try:
            with open(out_path, "wb") as f:
                f.write(blob)
        except FileNotFoundError:
            os.makedirs("/output", exist_ok=True)
            with open(out_path, "wb") as f:
                f.write(blob)
    else:
        sys.stdout.buffer.write(blob)


main()
