## function will be f(x) = (5 (x) + 1)
def encrypt_via_function(text):
    result = ""

    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            result += chr((((ord(char) - start )* 5 ) + 1 ) % 26 + start)

        else:
            result +=char

    return result


## the reverse function of that is ((x - 1)*21) caz D(x) = 21(x - 1) mod 26
def decrypt_via_function(text):
    result = ""

    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            result += chr((((ord(char) - start) - 1 ) *21) %26 +
                          start)

        else:
            result += char

    return result


## main function
## lol avrg c++ programmmer
def main():
    name = "SALAM"
    encrypted_name = "TBMBN"
    #print((encrypt(name,1)))
    #print((decrypt(encrypted_name,1)))
    encrypted_name_via_function = encrypt_via_function(name)
    decrypted_name_via_function = decrypt_via_function(encrypted_name_via_function)
    print(encrypted_name_via_function)
    print(decrypted_name_via_function)


if 1 == 1:
    main()
