#!/usr/bin/env python3
"""Zov: utilitários locais de segurança e launcher de 300 opções."""

import hashlib
import os
import secrets
import stat
import string
from dataclasses import dataclass
from typing import Callable, Dict


@dataclass(frozen=True)
class ZovTool:
    number: int
    name: str
    category: str
    description: str


def create_tools() -> Dict[int, ZovTool]:
    categories = (
        "Sistema",
        "Arquivos",
        "Rede",
        "Texto",
        "Dados",
        "Segurança",
        "Desenvolvimento",
        "Utilidades",
    )
    tools: Dict[int, ZovTool] = {}

    implemented = {
        1: ZovTool(
            1,
            "Gerador de senha segura",
            "Segurança",
            "Gera uma senha aleatória localmente, sem salvá-la.",
        ),
        2: ZovTool(
            2,
            "Hash SHA-256 de arquivo",
            "Integridade",
            "Calcula o SHA-256 de um arquivo local para verificar integridade.",
        ),
        3: ZovTool(
            3,
            "Verificador de permissões",
            "Segurança",
            "Verifica permissões de leitura e gravação de um arquivo local.",
        ),
    }

    for number in range(1, 301):
        category = categories[(number - 1) % len(categories)]
        tools[number] = implemented.get(
            number,
            ZovTool(
                number=number,
                name=f"Ferramenta {number}",
                category=category,
                description="Ainda não implementada.",
            ),
        )
    return tools


TOOLS = create_tools()
HANDLERS: Dict[int, Callable[[], None]] = {}


def generate_password() -> None:
    try:
        length = int(input("Comprimento da senha (16-128): ").strip())
    except ValueError:
        print("Informe um número inteiro.")
        return

    if not 16 <= length <= 128:
        print("O comprimento deve estar entre 16 e 128.")
        return

    groups = [
        string.ascii_lowercase,
        string.ascii_uppercase,
        string.digits,
        "!@#$%^&*()-_=+[]{}:,.?",
    ]
    alphabet = "".join(groups)
    password = [secrets.choice(group) for group in groups]
    password.extend(secrets.choice(alphabet) for _ in range(length - len(password)))
    secrets.SystemRandom().shuffle(password)
    print("Senha gerada (não a compartilhe):")
    print("".join(password))


def hash_file() -> None:
    path = input("Caminho do arquivo local: ").strip()
    if not path:
        print("Caminho não informado.")
        return

    digest = hashlib.sha256()
    try:
        with open(os.path.expanduser(path), "rb") as file:
            for chunk in iter(lambda: file.read(1024 * 1024), b""):
                digest.update(chunk)
    except FileNotFoundError:
        print("Arquivo não encontrado.")
        return
    except PermissionError:
        print("Sem permissão para ler esse arquivo.")
        return
    except OSError as error:
        print(f"Não foi possível ler o arquivo: {error}")
        return

    print(f"SHA-256: {digest.hexdigest()}")


def check_file_permissions() -> None:
    path = input("Caminho do arquivo local: ").strip()
    if not path:
        print("Caminho não informado.")
        return

    try:
        file_stat = os.stat(os.path.expanduser(path))
    except FileNotFoundError:
        print("Arquivo não encontrado.")
        return
    except PermissionError:
        print("Sem permissão para consultar esse arquivo.")
        return
    except OSError as error:
        print(f"Não foi possível consultar o arquivo: {error}")
        return

    if os.name != "posix":
        print("A verificação de bits POSIX está disponível em Linux, Kali e Termux.")
        return

    mode = stat.S_IMODE(file_stat.st_mode)
    print(f"Permissões POSIX: {mode:04o}")
    issues = []
    if mode & (stat.S_IWGRP | stat.S_IWOTH):
        issues.append("grupo ou outros usuários podem modificar o arquivo")
    if mode & stat.S_IROTH and os.path.basename(path).lower().startswith(
        (".env", "id_", "secret", "credential")
    ):
        issues.append("arquivo com nome potencialmente sensível pode ser lido por todos")

    if issues:
        for issue in issues:
            print(f"ATENÇÃO: {issue}.")
    else:
        print("Nenhuma permissão de risco básico detectada.")


def show_tool(number: int) -> None:
    tool = TOOLS[number]
    print(f"\n[{tool.number}] {tool.name}")
    print(f"Categoria: {tool.category}")
    print(f"Descrição: {tool.description}")
    handler = HANDLERS.get(number)
    if handler:
        handler()


def list_tools() -> None:
    for number, tool in TOOLS.items():
        print(f"{number:3}: {tool.name} [{tool.category}]")


def main() -> None:
    print("Zov - 300 ferramentas")

    while True:
        try:
            choice = input("\nSelecione (1-300, help, 0=sair): ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\nEncerrando.")
            break

        if choice in {"0", "q", "quit", "sair"}:
            print("Encerrando.")
            break
        if choice in {"help", "h", "?", "ls", "list"}:
            list_tools()
            continue

        try:
            number = int(choice)
        except ValueError:
            print("Opção inválida. Use help, um número de 1 a 300 ou 0 para sair.")
            continue

        if number not in TOOLS:
            print("Opção fora do intervalo. Use um número de 1 a 300.")
            continue

        show_tool(number)


HANDLERS.update(
    {
        1: generate_password,
        2: hash_file,
        3: check_file_permissions,
    }
)


if __name__ == "__main__":
    main()
