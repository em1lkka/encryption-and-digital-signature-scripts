from cryptography.fernet import Fernet

with open("plik.txt", "w") as f:
    f.write("hello world :)")

klucz = Fernet.generate_key()
with open("klucz.key", "wb") as f:
    f.write(klucz)

szyfrowanie = Fernet(klucz)
with open("plik.txt", "rb") as f:
    dane = f.read()

zaszyfrowane = szyfrowanie.encrypt(dane)
with open("plik_zaszyfrowany.txt", "wb") as f:
    f.write(zaszyfrowane)

print(f"Zaszyfrowany plik: {zaszyfrowane}")

