"""Senhas embaralhadas. Para cadastrar alguém, rode: python senhas.py"""
import hashlib
import hmac
import secrets

ITERACOES = 600_000


def gerar_hash(senha: str) -> str:
    sal = secrets.token_hex(16)
    h = hashlib.pbkdf2_hmac("sha256", senha.encode(), bytes.fromhex(sal), ITERACOES).hex()
    return f"{ITERACOES}${sal}${h}"


def senha_confere(senha: str, guardado: str) -> bool:
    try:
        n, sal, h = guardado.split("$")
        calc = hashlib.pbkdf2_hmac("sha256", senha.encode(), bytes.fromhex(sal), int(n)).hex()
        return hmac.compare_digest(calc, h)
    except (ValueError, AttributeError):
        return False


if __name__ == "__main__":
    from getpass import getpass

    usuario = input("Usuário (ex.: nome.funcao): ").strip()
    nome = input("Nome completo: ").strip()
    senha = getpass("Senha nova (12 caracteres ou mais): ")
    if len(senha) < 12:
        raise SystemExit("Senha curta demais.")
    print("\nCole nos Secrets do Streamlit:\n")
    print(f'[usuarios."{usuario}"]\nnome_completo = "{nome}"\nsenha_hash = "{gerar_hash(senha)}"')
