import base64
import hashlib
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Protocol.KDF import PBKDF2
from Crypto.Hash import SHA256
from Crypto.Cipher._mode_gcm import GcmMode

def derivar_chave(senha: str, salt: bytes, iterations: int = 20000) -> bytes:
    """Deriva uma chave de 32 bytes (AES-256) usando PBKDF2 com HMAC-SHA256."""
    return hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), salt, iterations, dklen=32)

def criptografar_aes_gcm(texto: str, senha: str) -> str:
    """Criptografa o texto usando AES-256-GCM."""
    salt = get_random_bytes(16)
    chave = derivar_chave(senha, salt, 20000)
    nonce = get_random_bytes(12)
    cipher = AES.new(chave, AES.MODE_GCM, nonce=nonce)
    ciphertext, tag = cipher.encrypt_and_digest(texto.encode("utf-8"))
    blob = salt + nonce + tag + ciphertext
    return base64.b64encode(blob).decode("utf-8")

def descriptografar_aes_gcm(token_b64: str, senha: str) -> str:
    """Descriptografa o token base64 usando AES-256-GCM."""
    try:
        data = base64.b64decode(token_b64.strip())
    except Exception:
        raise ValueError("Token inválido: erro ao decodificar Base64.")

    if len(data) < 44:
        raise ValueError("Token muito curto ou corrompido.")

    salt = data[:16]
    nonce = data[16:28]
    tag = data[28:44]
    ciphertext = data[44:]
    chave = derivar_chave(senha, salt, 20000)
    cipher = AES.new(chave, AES.MODE_GCM, nonce=nonce)

    try:
        texto_bytes = cipher.decrypt_and_verify(ciphertext, tag)
        return texto_bytes.decode("utf-8")
    except ValueError:
        raise ValueError("Falha na verificação do MAC (chave errada ou dados corrompidos).")

def main():
    while True:
        print("\n=== SISTEMA DE CRIPTOGRAFIA AES-GCM ===")
        print("\n1 - Criptografar uma frase")
        print("2 - Descriptografar uma frase")
        print("3 - Sair")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            texto = input("\nDigite a frase para criptografar: ").strip()
            if not texto:
                print("Entrada vazia. Tente novamente.")
                continue

            senha = input("Digite a chave para criptografar: ").strip()
            if not senha:
                print("A chave não pode ser vazia.")
                continue

            try:
                resultado = criptografar_aes_gcm(texto, senha)
                print("\nTexto criptografado (copie e guarde):")
                print(resultado)
                print("\nUse a MESMA chave para descriptografar.")
            except Exception as e:
                print(f"\nErro durante a criptografia: {str(e)}")

        elif opcao == "2":
            print("\nCole o texto criptografado. Pressione Enter duas vezes ao final:")
            lines = []
            try:
                while True:
                    line = input()
                    if line == "":
                        break
                    lines.append(line.strip())
            except (EOFError, KeyboardInterrupt):
                pass

            token = "".join(lines).strip()
            if not token:
                print("\nNenhum texto criptografado fornecido.")
                continue

            senha = input("Digite a chave usada para criptografar: ").strip()
            if not senha:
                print("A chave não pode ser vazia.")
                continue

            try:
                resultado = descriptografar_aes_gcm(token, senha)
                print("\nTexto descriptografado:")
                print(resultado)
            except Exception as e:
                print(f"\nErro: {str(e)}")

        elif opcao == "3":
            print("Encerrando...")
            break

        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()
