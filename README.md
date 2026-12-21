# Zov

Um launcher em linha de comando com 300 ferramentas organizadas em um único script Python.

## Requisitos

- Python 3.8 ou superior

## Uso

```bash
python3 zov.py
```

Digite um número de `1` a `300` para selecionar uma ferramenta. Digite `0` para sair ou `help` para listar todas as opções.

## Estrutura

- `zov.py`: registro e interface interativa das 300 ferramentas

## Personalização

Cada ferramenta pode ser implementada em `tool_functions.py` ou na própria classe `ZovTool`. Atualmente, todas as entradas usam uma implementação segura que exibe nome, categoria e descrição até a função específica ser adicionada.
