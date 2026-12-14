import hashlib
import hmac
import os
import sqlite3

# Parâmetros do scrypt (custo de CPU/memória do hash).
_N, _R, _P = 2**14, 8, 1

# Hash falso, usado para gastar o mesmo tempo quando o usuário não existe
# (evita enumerar usuários pela diferença de tempo de resposta).
_SALT_FALSO = b"\x00" * 16
_HASH_FALSO = hashlib.scrypt(b"x", salt=_SALT_FALSO, n=_N, r=_R, p=_P)


def gerar_hash(senha: str, salt: bytes | None = None) -> tuple[bytes, bytes]:
    """Usado no cadastro: guarde salt e hash, nunca a senha."""
    salt = salt or os.urandom(16)
    h = hashlib.scrypt(senha.encode(), salt=salt, n=_N, r=_R, p=_P)
    return salt, h


def fazer_login(usuario: str, senha: str) -> str:
    if not usuario or not senha or len(usuario) > 100 or len(senha) > 200:
        return "Acesso Negado."

    conexao = sqlite3.connect("banco_de_dados.db")
    try:
        cursor = conexao.cursor()
        # Consulta parametrizada: o valor nunca vira parte do SQL.
        cursor.execute(
            "SELECT password_salt, password_hash FROM usuarios WHERE username = ?",
            (usuario,),
        )
        linha = cursor.fetchone()
    finally:
        conexao.close()

    salt, hash_salvo = linha if linha else (_SALT_FALSO, _HASH_FALSO)
    hash_tentativa = hashlib.scrypt(senha.encode(), salt=salt, n=_N, r=_R, p=_P)

    # Comparação em tempo constante.
    if linha and hmac.compare_digest(hash_tentativa, hash_salvo):
        return "Acesso Permitido!"
    return "Acesso Negado."
