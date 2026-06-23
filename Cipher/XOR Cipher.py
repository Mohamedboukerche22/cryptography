# xor is ^ logic operation  1^1 = 0 and 0^1 = 1  and 0^0 = 0 and 1^0 = 1
def xor_encrypt(text,key):
    return ''.join(chr(ord(c) ^ key) for c in text)


def xor_decrypt(text,key):
    return xor_encrypt(text,key)

def main():
    name = "SALAM"
    encrypted_name = xor_encrypt(name,21)
    decrypted_name = xor_decrypt(encrypted_name,21)
    print(encrypted_name)
    print(decrypted_name)

if 1 == 1:
    main()
