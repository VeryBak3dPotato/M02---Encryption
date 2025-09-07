import os
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization, hashes

# Symmetric Encryption (Fernet)
symmetric_key = Fernet.generate_key()
fernet = Fernet(symmetric_key)
message = b"Hello, this is a secret message!"
symmetric_encrypted = fernet.encrypt(message)
symmetric_decrypted = fernet.decrypt(symmetric_encrypted)

# Asymmetric Encryption (RSA)
private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
public_key = private_key.public_key()

asymmetric_encrypted = public_key.encrypt(
    message,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)
asymmetric_decrypted = private_key.decrypt(
    asymmetric_encrypted,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

# Save results to a text file
def b2s(b):
    return b.decode() if isinstance(b, bytes) else str(b)

with open("encryption_results.txt", "w") as f:
    f.write("SYMMETRIC ENCRYPTION (Fernet)\n")
    f.write(f"Key: {symmetric_key.decode()}\n")
    f.write(f"Input: {message.decode()}\n")
    f.write(f"Encrypted: {symmetric_encrypted.decode()}\n")
    f.write(f"Decrypted: {symmetric_decrypted.decode()}\n\n")

    f.write("ASYMMETRIC ENCRYPTION (RSA)\n")
    f.write("Public Key: " + public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    ).decode() + "\n")
    f.write("Private Key: " + private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.TraditionalOpenSSL,
        encryption_algorithm=serialization.NoEncryption()
    ).decode() + "\n")
    f.write(f"Input: {message.decode()}\n")
    f.write(f"Encrypted: {asymmetric_encrypted.hex()}\n")
    f.write(f"Decrypted: {asymmetric_decrypted.decode()}\n")

print("Encryption demo complete. See encryption_results.txt for details.")
