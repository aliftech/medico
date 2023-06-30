import os
import binascii

def generate():
    data = binascii.hexlify(os.urandom(30))
    return data

print(generate())