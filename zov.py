#!/usr/bin/env python3
"""Zov: launcher interativo com 300 ferramentas registradas."""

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

    for number in range(1, 301):
        category = categories[(number - 1) % len(categories)]
        tools[number] = ZovTool(
            number=number,
            name=f"Ferramenta {number}",
            category=category,
            description="Ferramenta registrada para implementação futura.",
        )
    return tools


TOOLS = create_tools()


def show_tool(number: int) -> None:
    tool = TOOLS[number]
    print(f"\n[{tool.number}] {tool.name}")
    print(f"Categoria: {tool.category}")
    print(f"Descrição: {tool.description}")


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


if __name__ == "__main__":
    main()
