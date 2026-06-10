from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

with open("plik.txt", "w") as f:
    f.write("hello world :)")

klucz_prywatny = rsa.generate_private_key(public_exponent=65537, key_size=2048)
klucz_publiczny = klucz_prywatny.public_key()

with open("plik.txt", "rb") as f:
    dane = f.read()

podpis = klucz_prywatny.sign(dane, padding.PKCS1v15(), hashes.SHA256())
with open("podpis.sig", "wb") as f:
    f.write(podpis)

try:
    klucz_publiczny.verify(podpis, dane, padding.PKCS1v15(), hashes.SHA256())
    print("OK: Podpis prawidłowy")
except:
    print("ERR: Podpis nieprawidłowy")