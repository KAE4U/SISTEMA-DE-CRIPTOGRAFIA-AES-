# 🔐 Sistema de Criptografia AES-256-GCM em Python

Aplicação desenvolvida em Python para criptografia e descriptografia de textos utilizando **AES-256 no modo GCM (Galois/Counter Mode)**, garantindo confidencialidade e integridade dos dados.

O projeto implementa boas práticas modernas de segurança, incluindo derivação segura de chave, uso de salt aleatório, nonce único e verificação de autenticidade via MAC.

---

## 🚀 Tecnologias Utilizadas

- Python 3
- PyCryptodome
- AES-256-GCM
- PBKDF2 (HMAC-SHA256)
- Base64 Encoding

---

## 🔒 Conceitos de Segurança Aplicados

✔ Derivação segura de chave usando PBKDF2 com HMAC-SHA256  
✔ Geração de salt aleatório (16 bytes)  
✔ Uso de nonce seguro (12 bytes)  
✔ Autenticação via GCM (MAC embutido)  
✔ Verificação de integridade dos dados  
✔ Tratamento de erros para tokens inválidos ou corrompidos  

---

## 🧠 Como Funciona

### 🔑 Derivação de Chave
A senha fornecida pelo usuário não é utilizada diretamente como chave.

Ela passa por um processo de derivação usando:

- PBKDF2
- 20.000 iterações
- SHA256
- Salt aleatório

Isso gera uma chave segura de 32 bytes (AES-256).

---

### 🔐 Processo de Criptografia

1. Geração de salt aleatório
2. Derivação da chave
3. Geração de nonce
4. Criptografia com AES-GCM
5. Geração de tag de autenticação
6. Concatenação:  
   `salt + nonce + tag + ciphertext`
7. Codificação final em Base64

---

### 🔓 Processo de Descriptografia

1. Decodificação Base64
2. Extração de:
   - Salt
   - Nonce
   - Tag
   - Ciphertext
3. Derivação da chave
4. Verificação de integridade (MAC)
5. Retorno do texto original

Caso a chave esteja incorreta ou os dados tenham sido alterados, o sistema bloqueia a descriptografia.

---

## 📦 Estrutura do Projeto

O sistema funciona via interface de linha de comando (CLI).

---

## ▶ Como Executar

### 1️⃣ Instalar dependências

```bash
pip install pycryptodome
