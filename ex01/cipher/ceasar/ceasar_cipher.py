"""Simple Caesar cipher implementation for the assignment"""

class CeasarCipher:
    def __init__(self):
        pass

    def encrypt_text(self, plain_text: str, key: int) -> str:
        key = int(key) % 26
        encrypted = ""
        for ch in plain_text:
            if ch.isalpha():
                base = ord('A') if ch.isupper() else ord('a')
                encrypted += chr((ord(ch) - base + key) % 26 + base)
            else:
                encrypted += ch
        return encrypted

    def decrypt_text(self, encrypted_text: str, key: int) -> str:
        return self.encrypt_text(encrypted_text, -int(key))
# End of file - only include single CeasarCipher class
