def encrypt(text,shift):
    result = ""

    for char in text :
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - start + shift) % 26 + start)
        else :
            result +=char

    return result



def decrypt(text,shift):
    return(encrypt(text,-shift))


def main():
    name = "SALAM"
    encrypted_name = "TBMBN"
    print((encrypt(name,1)))
    print((decrypt(encrypted_name,1)))


if 1 == 1:
    main()
