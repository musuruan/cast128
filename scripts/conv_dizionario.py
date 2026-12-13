#!/usr/bin/python3

from cifratura import decrypt_bytes, encrypt_pet_string

fi = open("R.dump", "rb")
fo = open("r", "wb")

fo.write(b'\x00')
fo.write(b'\xd8')

b = b''
fi.seek(2048) # $d800
while (True):
    d = fi.read(1)
    if not d:
        break
    if d[0] == 255:
        break
    if d[0] < 128:
        b = b + d
    else:
        b = b + d
        s = decrypt_bytes(b, 125)
        b = encrypt_pet_string(s, 125)
        fo.write(b)
        b = b''
        tp = fi.read(1)
        fo.write(tp)
        co = fi.read(1)
        fo.write(co)

fi.close()
fo.close()

