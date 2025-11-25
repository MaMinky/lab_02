class VigenereCipher:
    def __init__(self):
        # Hàm khởi tạo, không cần thiết lập gì đặc biệt
        pass

    def encrypt_text(self, plain_text, key):
        """Mã hóa văn bản bằng thuật toán Vigenere."""
        encrypted_text = ""
        key = key.upper()
        key_index = 0
        key_len = len(key)

        for char in plain_text:
            if char.isalpha():
                key_char = key[key_index % key_len]
                key_shift = ord(key_char) - ord('A')
                
                if char.isupper():
                    base = ord('A')
                else:
                    base = ord('a')
                    
                encrypted_char_ord = (ord(char) - base + key_shift) % 26 + base
                encrypted_text += chr(encrypted_char_ord)
                
                key_index += 1
            else:
                encrypted_text += char

        return encrypted_text


    def decrypt_text(self, encrypted_text, key):
        decrypted_text = ""
        key = key.upper()
        key_index = 0
        key_len = len(key)

        for char in encrypted_text:
            if char.isalpha():
                key_char = key[key_index % key_len]
                key_shift = ord(key_char) - ord('A')
                
                if char.isupper():
                    base = ord('A')
                else:
                    base = ord('a')
                    
                decrypted_char_ord = (ord(char) - base - key_shift) % 26 + base
                decrypted_text += chr(decrypted_char_ord)
                
                key_index += 1
            else:
                decrypted_text += char

        return decrypted_text