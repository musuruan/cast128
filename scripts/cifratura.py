"""
Decodifica e codifica delle stringhe
"""

from petconv import asc_to_pet_b

def decrypt_bytes(b: bytes, key: int) -> str:
    """
    Decifra una sequenza di bytes in una stringa ASCII.
    L'ultimo byte della sequenza ha il bit 7 alto (>= 128) per indicare il terminatore.
    """
    s = ""
    for byte_val in b:
        if byte_val >= 128:
            byte_val &= 0x7F
        val = key - byte_val
        s += chr(val)
    return s

def encrypt_pet_string(s: str, key: int) -> bytes:
    """
    Converte una stringa ASCII in PETSCII e la cifra.
    """
    b = b''
    n = len(s)
    for i in range(n):
        pet_val = asc_to_pet_b(ord(s[i]))
        enc_val = key - pet_val
        if i == n - 1:
            enc_val |= 0x80
        b += bytes([enc_val])
    return b

