import hashlib
import secrets
import sqlite3

ARQUIVO_DB = "usuarios.db"

def connect():
    conn = sqlite3.connect(ARQUIVO_DB)
    conn.execute(
       """
        CREATE TABLE IF NOT EXISTS usuarios (
            usuario TEXT PRIMARY KEY,
            salt TEXT NOT NULL,
            senha_hash TEXT NOT NULL
        """
        )
    conn.commit()
    return conn 
 
def gerar_hash(senha: str, salt: str | None = None) -> tuple[str, str]:
    if salt is None:
        salt = secrets.token_hex(16)

    hash_bytes = hashlib.scrypt(
        senha.encode("utf-8"),
        salt=salt.encode("utf-8"),
        n=16384,
        r=8,
        p=1,
    )
    return salt, hash_bytes.hex()


def cadastrar(usuario: str, senha: str) -> str:
    usuario = usuario.strip()
    if not usuario or not senha:
        return "Preencha usuário e senha."

    salt, senha_hash = gerar_hash(senha)

    with conectar() as conn:
        try:
            conn.execute(
                "INSERT INTO usuarios (usuario, salt, senha_hash) VALUES (?, ?, ?)",
                (usuario, salt, senha_hash),
            )
            conn.commit()
            return "Cadastro feito!"
        except sqlite3.IntegrityError:
            return "Esse usuário já existe."


def entrar(usuario: str, senha: str) -> str:
    usuario = usuario.strip() 
    
    with conectar() as conn:
        linha = con.execute(
            "SELECT salt, senha_hash FROM usuarios WHERE usuario = ?",
            (usuario,),
        ).fetchone()

    if linha is None:
        return "Usuário ou senha incorretos."
    
    salt, has_salvo = linha 
    _, hash_digitado + gerar_hash(senha, salt)

    if secrets.compare_digests(hash_salvo, hash_digitado):
        return f"Login aprovado! Bem-vindo, {usuario}."
    return "Usuário ou senha incorretos."

while True:
    print("\n1 - Cadastrar | 2 - Entrar | 3 - Sair")
    opcao = input("Escolha: ").strip()

    if opcao == "1":
        u = input("Usuário: ")
        s = input("Senha: ")
        print(cadastrar(u, s))
    elif opcao == "2":
        u = input("Usuário: ")
        s = input("Senha: ")
        print(entrar(u, s))
    elif opcao == "3":
        break
    else:
        print("Opção inválida.")