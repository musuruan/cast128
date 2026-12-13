#!/usr/bin/python3

from cifratura import decrypt_bytes

f = open("R.dump", "rb")

b = b''
f.seek(2048) # $d800
while (True):
    d = f.read(1)
    if not d:
        break
    if d[0] == 255:
        break
    if d[0] < 128:
        b = b + d
    else:
        b = b + d
        s = decrypt_bytes(b, 125)
        print(s)
        b = b''
        tp = f.read(1)
        print("TP", int.from_bytes(tp))
        co = f.read(1)
        print("CO", int.from_bytes(co))

#print(f.tell())        # 8235 = $F82b
f.close()

