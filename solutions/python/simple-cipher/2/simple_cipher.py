# Importing required modules
import secrets
import string

class Cipher:
    """Initializing the Cipher class"""
    def __init__(self, key=None):
        self.key = key
        if not self.key:
            self.key = ''.join(secrets.choice(string.ascii_lowercase) for _ in range(100))
        
    def encode(self, text):
        """Encode the text: shifting the letter with key"""
        encoded_chars = []
        for index, encode_chr in enumerate(text):
            key_char = self.key[index % len(self.key)]
            shift = ord(key_char) - ord('a')
            encoded_char = chr(((ord(encode_chr) - ord('a') + shift) % 26) + ord('a'))
            encoded_chars.append(encoded_char)
        return "".join(encoded_chars)
    
    def decode(self, text):
        """Decode the text: shifting the letter back with key"""
        decoded_chars = []
        for index, decode_chr in enumerate(text):
            key_char = self.key[index % len(self.key)]
            shift = ord(key_char) - ord('a')
            decoded_char = chr(((ord(decode_chr) - ord('a') - shift) % 26) + ord('a'))
            decoded_chars.append(decoded_char)
        return ''.join(decoded_chars)