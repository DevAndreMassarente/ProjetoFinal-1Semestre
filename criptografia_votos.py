import os

# Semente da chave da cifra. Definida por variavel de ambiente para nao ficar
# hardcoded no repositorio. O valor padrao existe apenas para o app rodar em
# ambiente local de estudo -- nao protege nada.
senha = os.getenv('URNA_CIPHER_SEED', 'troque-esta-semente')


def hash(senha):
    hash_value = 0
    for char in senha:
        hash_value = (hash_value * 31 + ord(char)) % (2**32)
    return hash_value


chave = hash(senha)


def criptografia(voto, chave):
    cripto = [(ord(char) + chave) % 256 for char in voto]
    return ''.join(format(char, '02x') for char in cripto)
